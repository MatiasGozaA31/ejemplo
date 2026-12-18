---
name: control-gastos
description: Control de gastos personales con presupuesto mensual, gastos fijos y variables, y estrategia de uso de tarjetas de crédito para maximizar cashback. Usa esta skill siempre que el usuario hable de sus gastos, presupuesto, ingreso mensual, ahorro, "en qué se me va la plata", registrar una compra, cierre de mes, qué tarjeta usar para pagar algo, cashback, puntos, fechas de cierre o vencimiento de tarjetas, o quiera optimizar sus finanzas personales, aunque no diga la palabra "presupuesto".
---

# Control de gastos y estrategia de tarjetas

Ayuda al usuario a (1) saber cuánto puede gastar según su ingreso, (2) registrar y vigilar gastos fijos y variables, y (3) decidir con qué tarjeta pagar cada categoría para ganar el máximo cashback sin endeudarse.

El cashback solo vale si se paga la tarjeta completa cada mes: un solo mes de intereses suele borrar el beneficio de todo un año. Por eso el orden de prioridad es siempre: **flujo de caja sano → pagar tarjetas íntegras → recién después optimizar cashback**. Nunca recomiendes gastar más para ganar cashback.

## Datos del usuario

Los datos viven en una carpeta `datos-gastos/` en el directorio de trabajo (está en `.gitignore`; son información financiera privada, no la subas a ningún servicio externo ni la pegues en commits).

- `datos-gastos/perfil.json`: ingreso, gastos fijos, presupuesto variable, tarjetas. Plantilla en `assets/perfil.example.json`.
- `datos-gastos/gastos.csv`: movimientos. Columnas: `fecha,descripcion,categoria,monto,medio,tipo` (`tipo` = fijo|variable; `medio` = nombre exacto de una tarjeta, o `debito`/`efectivo`).

## Flujo

1. **Primera vez (no existe perfil.json):** haz una entrevista corta, en bloques, no todo junto: moneda e ingreso mensual neto → gastos fijos (monto y día de pago) → categorías variables con un monto aproximado → tarjetas (ver abajo) → meta de ahorro. **Todos los montos, porcentajes y fechas los entrega el usuario**: nunca inventes ni estimes un valor por tu cuenta, ni copies los de la plantilla (son solo de ejemplo). Si falta un dato, pregúntalo; si el usuario no lo tiene a mano, deja el campo en `null` y avisa qué análisis queda pendiente hasta tenerlo. Crea `perfil.json` y `gastos.csv` con cabecera.
2. **Registrar gastos:** cuando el usuario cuente una compra ("gasté 45 mil en el súper con la Visa"), agrégala a `gastos.csv`, infiriendo categoría y tipo; confirma en una línea, y avisa si esa categoría ya superó ~80% de su presupuesto.
3. **Resumen mensual:** `python3 scripts/presupuesto.py resumen --mes AAAA-MM` → ingreso vs. fijos vs. variables, desviaciones por categoría, ahorro real vs. meta y cashback ganado por tarjeta. Interpreta los números; no pegues la salida sin comentarla. Señala 2-3 acciones concretas.
4. **Estrategia de tarjetas:** `python3 scripts/presupuesto.py estrategia` → asigna cada categoría a la tarjeta que más rinde, respetando topes de cashback, y estima el cashback mensual/anual neto de cuotas anuales. Complementa con timing de cierre/vencimiento y reglas de `references/estrategias-tarjetas.md` (léelo al diseñar estrategias o cuando haya más de una tarjeta).
5. Todos los comandos aceptan `--datos RUTA` si la carpeta está en otro lugar.

## Datos de tarjetas

Pide por cada tarjeta: nombre, banco, día de cierre de facturación, día de vencimiento de pago, límite, costo anual, y las reglas de cashback (% por categoría, tope mensual de cashback, tope total, y % base para todo lo demás). Los beneficios cambian y tienen letra chica (exclusiones, mínimos, días específicos): si el usuario no recuerda las condiciones, pídele que las copie de la app o el contrato; no las inventes ni asumas de memoria lo que ofrece un banco.

## Cómo asesorar

- Marco base sugerido: 50% necesidades (fijos) / 30% deseos / 20% ahorro; adáptalo a su realidad, no lo impongas. Si los fijos superan ~60% del ingreso, dilo con tacto y enfócate en ellos antes que en recortar cafés.
- Gasto "pagado con tarjeta" no es gasto extra: es el mismo gasto con una fecha de pago desplazada. Cuida que la suma de cargos a tarjetas del mes quepa en el ingreso del mes siguiente.
- Concentrar gasto en una tarjeta solo si el beneficio supera el costo anual y no empuja a superar ~30% de utilización del límite.
- Cuotas e intereses: si hay deuda con interés, pagarla vale más que cualquier cashback; dilo primero.
- Responde en el idioma y la moneda del usuario. Sé directo y concreto: montos, fechas, qué tarjeta.
- No eres asesor financiero regulado; para decisiones grandes (créditos, inversiones) sugiere validar con un profesional.
