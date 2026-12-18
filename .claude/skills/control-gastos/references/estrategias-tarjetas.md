# Estrategias con tarjetas y cashback

Léelo al armar la estrategia o cuando el usuario tenga 2+ tarjetas. Los porcentajes de ejemplo son ilustrativos: usa siempre las reglas reales del usuario.

## 1. Asignación por categoría
Cada categoría va a la tarjeta con mayor tasa efectiva **hasta agotar el tope**; el excedente pasa a la segunda mejor, y lo que no tenga beneficio a la tarjeta con mejor tasa base. `scripts/presupuesto.py estrategia` hace este cálculo (greedy por tasa, respetando topes por regla y tope total por tarjeta).

## 2. Timing: cierre y vencimiento
- Una compra hecha **el día siguiente al cierre** se paga lo más tarde posible (hasta ~45-55 días después). Útil para compras grandes planificadas.
- Con dos tarjetas de cierres distintos (p. ej. día 5 y día 20), puedes escalonar los pagos y suavizar el flujo de caja.
- Ordena los vencimientos para que caigan después de tu fecha de sueldo, nunca antes.

## 3. Costo vs. beneficio
- Cashback anual neto = cashback mensual × 12 − costo anual. Si es ≤ 0, la tarjeta no se justifica (salvo otros beneficios que el usuario valore y use de verdad).
- Los topes importan más que las tasas: 5% con tope de 3.000/mes rinde menos que 1% sin tope en un gasto grande. Compara con montos reales.

## 4. Gastos fijos
Domicilia en tarjeta los fijos "pagables con tarjeta" (servicios, suscripciones, telefonía) en la de mejor tasa base: es cashback sin esfuerzo. Excluye lo que cobre recargo por pagar con tarjeta.

## 5. Riesgos que debes advertir
- Pagar solo el mínimo o en cuotas con interés anula el cashback.
- Utilización > 30% del límite puede afectar el historial crediticio.
- Ajustar hábitos de compra para "llegar al tope" es una trampa: el tope es un techo, no una meta.
- Las condiciones de cashback cambian; recomienda revisar T&C cada 6 meses.

## 6. Qué entregar al usuario
Una tabla simple: categoría → tarjeta → monto asignado → cashback estimado; luego 3 acciones priorizadas y la fecha exacta de cierre/vencimiento relevante del próximo mes.
