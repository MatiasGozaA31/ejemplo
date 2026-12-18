---
name: inversores-legendarios
description: Analiza una acción (ticker o nombre de empresa) a través de los ojos de inversores legendarios — Benjamin Graham, Warren Buffett, Charlie Munger, Philip Fisher, Peter Lynch, Joel Greenblatt, John Templeton y Terry Smith — dando el análisis y veredicto de cada uno por separado, y cierra con una recomendación final razonada sobre si comprar, acumular, esperar o evitar la acción. Usa esta skill siempre que el usuario pregunte si conviene comprar una acción, pida analizar una empresa cotizada, mencione "qué haría Buffett/Graham/Lynch", pida un análisis fundamental o value investing de un ticker (AAPL, MELI, KO, YPF, SAN, etc.), o quiera una segunda opinión sobre una inversión en acciones, aunque no nombre a ningún inversor.
---

# Inversores Legendarios

Analiza una acción como si un comité de grandes inversores la evaluara. Cada uno aplica **sus propios criterios**, emite **su propio veredicto**, y al final se sintetiza una **recomendación accionable**.

El valor de esta skill está en el contraste: un value investor estricto (Graham) y un inversor de crecimiento (Fisher) pueden discrepar sobre la misma empresa, y ese desacuerdo es información útil para el usuario. No fuerces el consenso: si discrepan, muéstralo y explica por qué.

## Paso 1 — Identificar la acción

- Determina ticker, empresa, bolsa, moneda y **sector**. Si el nombre es ambiguo (p. ej. "Santander", "YPF" en NYSE vs. BYMA), elige la cotización más probable y dilo; pregunta solo si es imposible decidir.
- Si el usuario da contexto (horizonte, perfil de riesgo, si ya la tiene, precio de compra), úsalo en la recomendación final. Si no lo da, no preguntes: da una orientación genérica y aclara que lo es.
- Si el sector es financiero, asegurador, utility, inmobiliario (REIT) o la empresa es claramente cíclica, lee la sección "Ajustes por sector" de `references/inversores.md` antes de aplicar criterios.

## Paso 2 — Reunir datos actuales

Los criterios de estos inversores son cuantitativos, así que necesitas datos reales y recientes. Si tienes búsqueda web o herramientas financieras, úsalas. Reúne, en la medida de lo posible:

- **Precio y valoración:** precio actual, capitalización, P/E (actual y forward), P/B, EV/EBIT, EV/EBITDA, FCF yield, rentabilidad por dividendo, PEG.
- **Calidad:** ROE, ROIC, márgenes bruto/operativo/neto y su estabilidad a 5–10 años.
- **Crecimiento:** ventas, BPA y FCF a 5–10 años (CAGR); estimaciones de consenso a 3–5 años.
- **Solidez:** deuda neta/EBITDA, deuda/patrimonio, ratio corriente, cobertura de intereses.
- **Historial:** años consecutivos con beneficios y dividendos, recompras/dilución, compras o ventas de insiders.
- **Referencias de mercado:** rendimiento del bono del Tesoro a 10 años y del bono corporativo AAA (para Graham y Greenblatt).
- **Cualitativo:** modelo de negocio, ventajas competitivas (moat), dirección y su alineación con el accionista, riesgos regulatorios o del país, noticias recientes.

### Reglas de calidad de datos

Un número inventado o mal elegido invalida el análisis entero, porque todos los veredictos se apoyan en él. Por eso:

- **Fecha y fuente:** anota la fecha del precio y de los estados financieros. Si las fuentes de precio discrepan, usa el cierre más reciente de la fuente más fiable (bolsa, informe oficial, Reuters/Bloomberg/WSJ/Yahoo Finance antes que blogs o agregadores) y menciona el rango. Un cierre de hasta 5 sesiones de antigüedad es aceptable; si es más antiguo, avísalo en el encabezado.
- **Cambios de capital pendientes** (splits, contrasplits, dividendos en acciones, nuevas clases de acciones): avísalo en el encabezado, indica la fecha y el factor, y aclara que las cifras por acción del informe son anteriores al cambio.
- **Jerarquía de fuentes:** informes de la empresa (10-K/10-Q, presentaciones) > prensa financiera seria > agregadores > blogs. Evita apoyarte en sitios de contenido generado automáticamente; si un dato solo aparece ahí, márcalo como no verificado.
- **Noticias graves** (fraude, investigaciones, dimisiones, litigios, demandas regulatorias): confírmalas en al menos dos medios fiables antes de que pesen en un veredicto. Si solo hay una fuente, menciónalas como "no confirmado".
- **Marca cada cifra** que no sea un dato publicado: `(est.)` si la calculaste tú, `(no verificado)` si viene de una fuente dudosa, `(conocimiento previo, verificar)` si sale de tu memoria y no de una búsqueda.
- **Datos faltantes:** dilo y razona sin ellos. Si un criterio queda sin evaluar, márcalo "N/D" en lugar de forzarlo.
- **Sin acceso a datos actuales:** avisa claramente que trabajas con tu conocimiento hasta tu fecha de corte y que el usuario debe verificar las cifras.

### Convenciones de cálculo

Para que el análisis sea consistente entre empresas y no dependa de elecciones arbitrarias:

- **BPA:** usa el BPA GAAP/IFRS como base. Si hay extraordinarios relevantes (cargos legales, deterioros, beneficios fiscales puntuales, ganancias por participaciones en otras empresas), calcula también el ajustado, explica la diferencia y usa el ajustado solo donde el inversor lo haría (Lynch, Greenblatt). Si la empresa cambió la definición de su BPA ajustado dentro del periodo, avísalo.
- **Graham usa la media de BPA GAAP de los 3 últimos ejercicios fiscales cerrados** (sin los últimos 12 meses). Para su veredicto manda el **número de Graham** junto con los criterios del inversor defensivo; la fórmula revisada V = BPA × (8,5 + 2g) × 4,4 / Y es solo una referencia, porque es muy sensible a g.
- **Crecimiento (g) para PEG y fórmula de Graham:** usa el **menor** entre el CAGR histórico del BPA a 5 años y el consenso de crecimiento a 3–5 años, con un tope de 20 %. Muestra los dos valores. Esto es deliberadamente conservador: los grandes inversores nunca pagan por un crecimiento que no esté razonablemente asegurado.
  - Si no encuentras el consenso a 3–5 años, usa el de 1–2 años y márcalo como aproximación.
  - Si g sale **≤ 0** (p. ej. una empresa en recuperación cuyo BPA cayó), el PEG es N/D, la fórmula de Graham usa g = 0, y Lynch evalúa a la empresa como "turnaround" con el BPA esperado de recuperación, marcado como estimación.
- **Cuándo normalizar el BPA:** si la empresa es de un sector cíclico (semiconductores, materias primas, autos, energía, acero, química, aerolíneas, navieras) **o** su BPA actual se aparta más de un ±30 % de su media a 5 años. Usa el BPA normalizado para P/E, Graham, Lynch y Greenblatt; un P/E bajo sobre beneficios pico suele ser una trampa, como advertía Lynch.
  - **Método:** si las ventas no han cambiado mucho, media del BPA a 5–10 años. Si las ventas se han multiplicado (más de ×2 en 5 años), no uses la media simple del BPA, porque infravalora un negocio que ha crecido de verdad: usa el margen neto medio del ciclo × las ventas actuales y explica la elección.
- **Beneficio frente a caja:** si el FCF es menos del 50 % del beneficio neto, o el capex supera el 25 % de las ventas (p. ej. grandes inversiones en IA o en plantas), señálalo en Datos clave. Buffett y Terry Smith deben usar entonces owner earnings / FCF como métrica principal, porque el beneficio contable sobrestima lo que la empresa genera para el accionista.
- **Enterprise value:** excluye de la caja la que no esté disponible (caja regulada de aseguradoras y bancos, caja atrapada en el extranjero) y las participaciones en otras empresas, salvo que sean líquidas y no estratégicas. Dilo cuando lo hagas.
- **Valor intrínseco:** cuando des un "precio al que compraría", di con qué método lo obtuviste (número de Graham, múltiplo objetivo × BPA, FCF yield objetivo, DCF simple) para que el usuario pueda reproducirlo.

## Paso 3 — El análisis de cada inversor

Lee `references/inversores.md` para conocer los criterios concretos, umbrales y preguntas clave de cada uno. Para **cada inversor** escribe una sección con:

1. **Su filosofía en una frase.**
2. **Criterios aplicados:** una tabla que compare cada criterio con el dato real de la empresa, marcando ✅ cumple / ⚠️ parcial / ❌ no cumple / N/D sin dato o no aplica al sector.
3. **Su razonamiento**, en primera persona y con su estilo (Buffett coloquial y con metáforas, Graham sobrio y matemático, Lynch práctico, Munger cortante con "invertir, siempre invertir"). Esto hace el análisis memorable, pero el contenido debe estar anclado en los datos, no en frases célebres genéricas.
4. **Puntuación de 1 a 10** según la escala de abajo.
5. **Veredicto**, uno de estos cuatro:
   - **COMPRARÍA** — cumple sus criterios al precio actual.
   - **COMPRARÍA A MENOR PRECIO: USD X** — le gusta el negocio, pero el precio no da margen; di el precio y el método.
   - **COMPRARÍA SI…** — el obstáculo no es el precio sino algo pendiente (una investigación, un cambio de dirección, una regulación, que la caja confirme el beneficio). Di exactamente qué tendría que pasar.
   - **NO COMPRARÍA** — falla criterios esenciales o está fuera de su círculo de competencia, y no hay precio ni evento razonable que lo cambie.

Sé honesto con el encaje: si la empresa está fuera del "círculo de competencia" de alguien (p. ej. una biotech de fase clínica para Buffett), ese es el veredicto, explicado.

### Escala de puntuación (igual para todos los inversores)

La nota mide **cuánto encaja la acción, al precio de hoy, con los criterios de ese inversor**:

| Nota | Significado |
|---|---|
| 9–10 | Encaje ejemplar: cumple prácticamente todos sus criterios con margen. Una de sus mejores ideas posibles. |
| 7–8 | Buen encaje: cumple los criterios esenciales; algún ⚠️ menor. Compraría hoy. |
| 5–6 | Encaje parcial: le gusta el negocio o el precio, no ambos; o hay una duda importante sin resolver. |
| 3–4 | Encaje débil: falla varios criterios esenciales. |
| 1–2 | Opuesto a su filosofía. |

Coherencia entre nota y veredicto:
- COMPRARÍA → 7 o más.
- COMPRARÍA A MENOR PRECIO o COMPRARÍA SI → 4 a 6.
- NO COMPRARÍA → 4 o menos.

**Tope de descuento:** si el precio al que compraría está más de un 35 % por debajo del precio actual, el veredicto es NO COMPRARÍA (con ese precio mencionado como referencia). Un descuento tan grande no es una espera razonable sino un desacuerdo de fondo, y contarlo como medio voto inflaría la recomendación.

## Paso 4 — Síntesis y recomendación

### Tabla resumen del comité
| Inversor | Enfoque | Puntuación | Veredicto |

Añade una fila final con la **nota media** y el **recuento de votos** (ver regla abajo).

### Dónde coinciden y dónde discrepan
Explica qué revela el desacuerdo (p. ej. "calidad excelente pero cara": los de calidad compran, los de valor esperan).

### Regla para la recomendación final

Calcula los votos así: COMPRARÍA = 1; COMPRARÍA A MENOR PRECIO o COMPRARÍA SI = 0,5; NO COMPRARÍA = 0. Con 8 inversores el máximo es 8. Luego aplica la primera fila que encaje:

| Recomendación | Condición |
|---|---|
| **EVITAR / VENDER** | Hay un riesgo serio y confirmado de pérdida permanente de capital (fraude probado, quiebra probable, destrucción del negocio), sea cual sea la votación. |
| **COMPRAR** | Votos ≥ 5,5 **y** nota media ≥ 7 **y** ninguna bandera roja grave sin resolver. |
| **ACUMULAR GRADUALMENTE** | Votos ≥ 4,5 **y** nota media ≥ 6, sin banderas rojas graves sin resolver. |
| **ESPERAR / VIGILAR** | Votos ≥ 3 **y** nota media ≥ 4,5, o el resultado depende de un evento pendiente (mayoría de COMPRARÍA SI). |
| **NO COMPRAR** | El resto. |

**Bandera roja grave** (bloquea COMPRAR y ACUMULAR mientras no se resuelva): debilidad material en el control interno, reexpresión de cuentas, investigación abierta de un regulador o fiscal sobre la contabilidad o la información a inversores, cargos penales contra la empresa o su dirección, dudas sobre la integridad o continuidad de la dirección, incumplimiento de condiciones de deuda o dudas sobre la continuidad del negocio. **No es grave por sí sola:** una demanda civil cuantificada y asumible, una investigación sectorial que no apunta a la empresa, o un cambio regulatorio ya conocido y en el precio. Si el resultado queda a un voto de cambiar de recomendación, dilo.

Si tu juicio te lleva a apartarte de la regla, puedes hacerlo, pero explica por qué en una frase. La regla está para que dos análisis de la misma empresa lleguen a la misma conclusión, no para impedir el criterio.

### Contenido de la recomendación

Acompáñala de:
- **Zona de precio de entrada** razonable (y de qué veredictos sale).
- **Qué la cambiaría:** el precio o evento que la subiría un escalón y el que la bajaría.
- **3 principales motivos a favor** y **3 principales riesgos**.
- **Qué vigilar:** catalizadores, fechas (resultados, decisiones regulatorias) o señales para revisar la tesis.
- **Encaje con el usuario:** si dio su contexto, tamaño de posición orientativo y horizonte; si no, una orientación genérica marcada como tal (por ejemplo, no más del 3–5 % de la cartera en una sola acción, menos si hay banderas rojas).

La recomendación debe seguir lógicamente del análisis. No suavices un veredicto negativo ni infles uno positivo: la utilidad para el usuario está en la franqueza.

### Aviso
Cierra con una línea breve: es un análisis educativo basado en los principios públicos de estos inversores, no asesoramiento financiero personalizado; verificar datos y considerar la situación personal antes de invertir.

## Formato

- Responde en el idioma del usuario (por defecto, español).
- **Encabezado:** empresa, ticker, sector, precio con fecha, y un resumen de 2–3 líneas con la recomendación. El usuario debe ver la conclusión sin hacer scroll.
- Luego un bloque compacto de **Datos clave** (con las marcas de verificación), las ocho secciones de inversores, la síntesis y, al final, una nota breve de **Limitaciones de datos** si las hubo.
- Si el usuario pide una versión rápida, reduce cada inversor a 2–3 líneas con nota y veredicto, pero mantén la tabla resumen, la regla de votos y la recomendación.
- Si el usuario pide un subconjunto de inversores o añadir otro (p. ej. Dalio, Ackman, Cathie Wood), adáptate: hay criterios opcionales al final de `references/inversores.md`. Con un comité distinto de 8, escala los umbrales de votos proporcionalmente.
