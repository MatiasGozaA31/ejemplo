#!/usr/bin/env python3
"""Resumen mensual y estrategia de tarjetas para control de gastos.

Uso:
  presupuesto.py resumen --mes AAAA-MM [--datos DIR]
  presupuesto.py estrategia [--datos DIR]
"""
import argparse, csv, json, sys
from collections import defaultdict
from pathlib import Path


def cargar(datos):
    d = Path(datos)
    try:
        perfil = json.loads((d / "perfil.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"No existe {d/'perfil.json'}. Crea el perfil primero (ver assets/perfil.example.json).")
    gastos = []
    f = d / "gastos.csv"
    if f.exists():
        with f.open(encoding="utf-8", newline="") as fh:
            for r in csv.DictReader(fh):
                r["monto"] = float(r["monto"])
                gastos.append(r)
    return perfil, gastos


def fmt(x, mon):
    return f"{mon} {x:,.0f}".replace(",", ".")


def ingreso_de(perfil, mes=None):
    """Ingreso del mes si hay uno específico (p. ej. sueldo distinto o adelantado); si no, el base."""
    base = perfil.get("ingreso_por_mes", {}).get(mes, perfil["ingreso_mensual"]) if mes else perfil["ingreso_mensual"]
    # Préstamos devueltos suman al ingreso del mes en que se recuperan (mes_devolucion).
    return base + sum(x["monto"] for x in perfil.get("por_cobrar", [])
                      if mes and x.get("devuelto") and x.get("mes_devolucion", x.get("mes")) == mes)


def fijos_de(perfil, mes=None):
    """Gastos fijos del mes, aplicando ajustes puntuales (ajustes_por_mes[mes].gastos_fijos = {nombre: monto})."""
    aj = perfil.get("ajustes_por_mes", {}).get(mes, {}).get("gastos_fijos", {}) if mes else {}
    return [dict(g, monto=aj.get(g["nombre"], g["monto"])) for g in perfil.get("gastos_fijos", [])]


def variables_de(perfil, mes=None):
    """Presupuesto variable del mes, con ajustes_por_mes[mes].presupuesto_variable encima del base."""
    base = dict(perfil.get("presupuesto_variable", {}))
    if mes:
        base.update(perfil.get("ajustes_por_mes", {}).get(mes, {}).get("presupuesto_variable", {}))
    return base


def vmax(v):
    return v["max"] if isinstance(v, dict) else v


def vmin(v):
    return v["min"] if isinstance(v, dict) else v


def regla(tarjeta, cat):
    cb = tarjeta.get("cashback", {})
    if cat in cb:
        return cat, cb[cat]
    return "default", cb.get("default", {"tasa": 0.0})


class Topes:
    """Lleva el cashback acumulado por (tarjeta, regla) y por tarjeta."""
    def __init__(self):
        self.regla = defaultdict(float)
        self.total = defaultdict(float)

    def aplicar(self, tarjeta, cat, monto):
        """Devuelve cashback ganado por `monto` gastado, respetando topes."""
        clave, r = regla(tarjeta, cat)
        cb = monto * r.get("tasa", 0.0)
        tope = r.get("tope_mensual")
        if tope is not None:
            cb = min(cb, max(0.0, tope - self.regla[(tarjeta["nombre"], clave)]))
        tope_t = tarjeta.get("tope_total_mensual")
        if tope_t is not None:
            cb = min(cb, max(0.0, tope_t - self.total[tarjeta["nombre"]]))
        self.regla[(tarjeta["nombre"], clave)] += cb
        self.total[tarjeta["nombre"]] += cb
        return cb

    def restante_en_gasto(self, tarjeta, cat):
        """Cuánto gasto adicional aún rinde cashback en esta tarjeta/categoría."""
        clave, r = regla(tarjeta, cat)
        tasa = r.get("tasa", 0.0)
        if tasa <= 0:
            return 0.0
        rest = float("inf")
        tope = r.get("tope_mensual")
        if tope is not None:
            rest = min(rest, (tope - self.regla[(tarjeta["nombre"], clave)]) / tasa)
        tope_t = tarjeta.get("tope_total_mensual")
        if tope_t is not None:
            rest = min(rest, (tope_t - self.total[tarjeta["nombre"]]) / tasa)
        return max(0.0, rest)


def resumen(perfil, gastos, mes):
    mon = perfil.get("moneda", "")
    ingreso = ingreso_de(perfil, mes)
    fijos_plan = sum(g["monto"] for g in fijos_de(perfil, mes))
    pres = variables_de(perfil, mes)
    delmes = sorted((g for g in gastos if g["fecha"].startswith(mes)), key=lambda g: g["fecha"])
    if not delmes:
        print(f"Sin gastos registrados en {mes}.")
    real_cat = defaultdict(float)
    real_tipo = defaultdict(float)
    for g in delmes:
        real_cat[g["categoria"]] += g["monto"]
        real_tipo[g.get("tipo", "variable")] += g["monto"]

    # Fijos: si aún no se registran, se asumen los planificados.
    fijos = real_tipo["fijo"] or fijos_plan
    var = real_tipo["variable"]
    total = fijos + var
    ahorro = ingreso - total
    if "ahorro_mensual" in perfil:
        meta = vmin(perfil["ahorro_mensual"])
    else:
        meta = ingreso * perfil.get("meta_ahorro_pct", 0) / 100

    print(f"== Resumen {mes} ==")
    print(f"Ingreso:            {fmt(ingreso, mon)}")
    print(f"Gastos fijos:       {fmt(fijos, mon)} ({fijos/ingreso:.0%})"
          + ("" if real_tipo["fijo"] else "  [planificado, sin registros]"))
    print(f"Gastos variables:   {fmt(var, mon)} ({var/ingreso:.0%})")
    print(f"Ahorro real:        {fmt(ahorro, mon)}  (meta {fmt(meta, mon)}) -> "
          + ("OK" if ahorro >= meta else f"faltan {fmt(meta-ahorro, mon)}"))
    print("\nVariables por categoría (real / presupuesto):")
    for cat in sorted(set(pres) | {c for c, v in real_cat.items()
                                   if any(g["categoria"] == c and g.get("tipo") != "fijo" for g in delmes)}):
        r = sum(g["monto"] for g in delmes if g["categoria"] == cat and g.get("tipo", "variable") != "fijo")
        p = vmax(pres.get(cat)) if pres.get(cat) is not None else None
        if p:
            pct = r / p
            marca = "EXCEDIDO" if pct > 1 else ("cerca del límite" if pct >= 0.8 else "")
            print(f"  {cat:<18}{fmt(r, mon):>18} / {fmt(p, mon):<18}{pct:>5.0%} {marca}")
        else:
            print(f"  {cat:<18}{fmt(r, mon):>18} / sin presupuesto")

    tarjetas = {t["nombre"]: t for t in perfil.get("tarjetas", [])}
    uso = defaultdict(float)
    topes = Topes()
    cb_tarj = defaultdict(float)
    for g in delmes:
        t = tarjetas.get(g.get("medio"))
        if t:
            uso[t["nombre"]] += g["monto"]
            cb_tarj[t["nombre"]] += topes.aplicar(t, g["categoria"], g["monto"])
    if tarjetas:
        print("\nTarjetas (cargos del mes / cashback estimado / utilización):")
        for n, t in tarjetas.items():
            lim = t.get("limite")
            u = f"{uso[n]/lim:.0%}" if lim else "n/d"
            print(f"  {n:<22}{fmt(uso[n], mon):>18}  cashback {fmt(cb_tarj[n], mon):>14}  uso {u}")
        print(f"  Cashback total estimado: {fmt(sum(cb_tarj.values()), mon)}")


def estrategia(perfil):
    mon = perfil.get("moneda", "")
    tarjetas = perfil.get("tarjetas", [])
    if not tarjetas:
        sys.exit("No hay tarjetas en el perfil.")
    gasto = defaultdict(float)
    for g in perfil.get("gastos_fijos", []):
        if g.get("pagable_con_tarjeta"):
            gasto[g.get("categoria", g["nombre"])] += g["monto"]
    for cat, m in perfil.get("presupuesto_variable", {}).items():
        gasto[cat] += vmax(m)

    topes = Topes()
    resto = dict(gasto)
    asign = defaultdict(float)  # (cat, tarjeta) -> gasto asignado
    cashback = defaultdict(float)
    # Greedy: recorrer (tarjeta, categoría) por tasa descendente.
    opciones = sorted(
        ((regla(t, c)[1].get("tasa", 0.0), t, c) for t in tarjetas for c in gasto),
        key=lambda x: -x[0])
    for tasa, t, c in opciones:
        if tasa <= 0 or resto[c] <= 0:
            continue
        monto = min(resto[c], topes.restante_en_gasto(t, c))
        if monto <= 0:
            continue
        cashback[t["nombre"]] += topes.aplicar(t, c, monto)
        asign[(c, t["nombre"])] += monto
        resto[c] -= monto

    print("== Estrategia: categoría -> tarjeta ==")
    for (c, n), m in sorted(asign.items()):
        print(f"  {c:<18}-> {n:<22}{fmt(m, mon):>18}")
    sin = {c: m for c, m in resto.items() if m > 0.5}
    if sin:
        print("\nSin cashback (usa la tarjeta con mejor tasa base o débito):")
        for c, m in sin.items():
            print(f"  {c:<18}{fmt(m, mon):>18}")
    print("\nCashback estimado por tarjeta (mensual / anual / costo anual / neto anual):")
    neto_total = 0.0
    for t in tarjetas:
        m = cashback[t["nombre"]]
        costo = t.get("costo_anual") or 0
        neto = m * 12 - costo
        neto_total += neto
        aviso = "  <- no se justifica" if neto <= 0 and any(a[1] == t["nombre"] for a in asign) else ""
        print(f"  {t['nombre']:<22}{fmt(m, mon):>14}{fmt(m*12, mon):>16}{fmt(costo, mon):>14}{fmt(neto, mon):>16}{aviso}")
    print(f"  Neto anual total: {fmt(neto_total, mon)}")
    print("\nTiming (compra grande planificada: usar el día siguiente al cierre):")
    for t in tarjetas:
        dc, dv = t.get("dia_cierre"), t.get("dia_vencimiento")
        if dc and dv:
            print(f"  {t['nombre']:<22}cierre día {dc} -> comprar el día {dc % 31 + 1}; vence día {dv}")


def flujo(perfil, mes=None):
    """Caja del mes: ingreso - fijos - deuda de tarjetas - variables - ahorro (escenario holgado y ajustado)."""
    mon = perfil.get("moneda", "")
    ing = ingreso_de(perfil, mes)
    lista_fijos = fijos_de(perfil, mes)
    fijos = sum(g["monto"] for g in lista_fijos)
    deudas = perfil.get("ajustes_por_mes", {}).get(mes, {}).get("deuda_tarjetas_proximo_mes", perfil.get("deuda_tarjetas_proximo_mes", []))
    conocida = sum(d["monto"] for d in deudas if d.get("monto") is not None)
    faltan = [d["tarjeta"] for d in deudas if d.get("monto") is None]
    var = variables_de(perfil, mes)
    v_min, v_max = sum(vmin(x) for x in var.values()), sum(vmax(x) for x in var.values())
    ah = perfil.get("ahorro_mensual", 0)
    a_min, a_max = vmin(ah), vmax(ah)
    print(f"== Flujo de caja {mes or 'mensual'} ==")
    print(f"Ingreso:                    {fmt(ing, mon)}")
    for g in lista_fijos:
        print(f"  fijo  {g['nombre']:<24}{fmt(g['monto'], mon):>16}")
    print(f"Fijos ({fijos/ing:.0%}):             {fmt(fijos, mon)}")
    for d in deudas:
        m = fmt(d["monto"], mon) if d.get("monto") is not None else "SIN DATO"
        print(f"  deuda tarjeta {d['tarjeta']:<18}{m:>16}")
    print(f"Deuda tarjetas ({conocida/ing:.0%}):     {fmt(conocida, mon)}"
          + (f"  (falta: {', '.join(faltan)})" if faltan else ""))
    comp = fijos + conocida
    print(f"Compromisos ({comp/ing:.0%}):        {fmt(comp, mon)}")
    print(f"Disponible tras compromisos: {fmt(ing-comp, mon)}")
    prestado = sum(x["monto"] for x in perfil.get("por_cobrar", []) if x.get("mes") == mes)
    if prestado:
        print(f"Prestado, por cobrar (sale de caja, no es gasto): {fmt(prestado, mon)}")
    comp += prestado
    print(f"Variables: {fmt(v_min, mon)} a {fmt(v_max, mon)}   Ahorro: {fmt(a_min, mon)} a {fmt(a_max, mon)}")
    print(f"Escenario holgado (variables y ahorro al mínimo): sobran {fmt(ing-comp-v_min-a_min, mon)}")
    print(f"Escenario exigente (variables y ahorro al máximo): sobran {fmt(ing-comp-v_max-a_max, mon)}")
    print(f"Máximo ahorro posible con variables al máximo: {fmt(ing-comp-v_max, mon)}")
    hecho = sum(x["monto"] for x in perfil.get("ahorro_realizado", []) if x.get("mes") == mes)
    if hecho:
        dest = ", ".join(sorted({x.get("destino", "") for x in perfil["ahorro_realizado"] if x.get("mes") == mes}))
        print(f"Ahorro/inversión ya hecho: {fmt(hecho, mon)} ({dest})")
        print(f"  falta para el mínimo: {fmt(max(0, a_min-hecho), mon)}   falta para el máximo: {fmt(max(0, a_max-hecho), mon)}")
        print(f"  libre hoy tras ese ahorro (antes de variables): {fmt(ing-comp-hecho, mon)}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    for n in ("resumen", "estrategia", "flujo"):
        s = sub.add_parser(n)
        s.add_argument("--datos", default="datos-gastos")
        if n == "resumen":
            s.add_argument("--mes", required=True, help="AAAA-MM")
        elif n == "flujo":
            s.add_argument("--mes", help="AAAA-MM (usa el ingreso específico de ese mes si existe)")
    a = p.parse_args()
    perfil, gastos = cargar(a.datos)
    if a.cmd == "resumen":
        resumen(perfil, gastos, a.mes)
    elif a.cmd == "flujo":
        flujo(perfil, a.mes)
    else:
        estrategia(perfil)


if __name__ == "__main__":
    main()
