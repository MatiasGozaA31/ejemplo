---
name: inversores-legendarios
description: Analiza una acción (ticker o nombre de empresa) a través de los ojos de inversores legendarios — Benjamin Graham, Warren Buffett, Charlie Munger, Philip Fisher, Peter Lynch, Joel Greenblatt, John Templeton y Terry Smith — dando el análisis y veredicto de cada uno por separado, y cierra con una recomendación final razonada sobre si comprar, acumular, esperar o evitar la acción. Usa esta skill siempre que el usuario pregunte si conviene comprar una acción, pida analizar una empresa cotizada, mencione "qué haría Buffett/Graham/Lynch", pida un análisis fundamental o value investing de un ticker (AAPL, MELI, KO, YPF, SAN, etc.), o quiera una segunda opinión sobre una inversión en acciones, aunque no nombre a ningún inversor.
---

# Inversores Legendarios

Analiza una acción como si un comité de grandes inversores la evaluara. Cada uno aplica **sus propios criterios**, emite **su propio veredicto**, y al final se sintetiza una **recomendación accionable**.

El valor de esta skill está en el contraste: un value investor estricto (Graham) y un inversor de crecimiento (Fisher) pueden discrepar sobre la misma empresa, y ese desacuerdo es información útil para el usuario. No fuerces el consenso: si discrepan, muéstralo y explica por qué.

## Paso 1 — Identificar la acción

- Determina ticker, empresa, bolsa y moneda. Si el nombre es ambiguo (p. ej. "Santander", "YPF" en NYSE vs. BYMA), elige la cotización más probable y dilo; pregunta solo si es imposible decidir.
- Si el usuario da contexto (horizonte, perfil de riesgo, si ya la tiene, precio de compra), úsalo en la recomendación final.

## Paso 2 — Reunir datos actuales

Los criterios de estos inversores son cuantitativos, así que necesitas datos reales y recientes. Si tienes búsqueda web o herramientas financieras, úsalas. Reúne, en la medida de lo posible:

- **Precio y valoración:** precio actual, capitalización, P/E (actual y forward), P/B, EV/EBIT, EV/EBITDA, FCF yield, rentabilidad por dividendo, PEG.
- **Calidad:** ROE, ROIC, márgenes bruto/operativo/neto y su estabilidad a 5–10 años.
- **Crecimiento:** ventas, beneficio por acción y FCF a 5–10 años (CAGR); estimaciones de crecimiento.
- **Solidez:** deuda neta/EBITDA, deuda/patrimonio, ratio corriente, cobertura de intereses.
- **Historial:** años consecutivos con beneficios y dividendos, recompras/dilución de acciones.
- **Cualitativo:** modelo de negocio, ventajas competitivas (moat), dirección y su alineación con el accionista, riesgos regulatorios o del país, noticias recientes.

Anota la **fecha** de los datos y la fuente. Si algún dato no está disponible, dilo y razona sin él en lugar de inventarlo — un número inventado invalida todo el análisis. Si no tienes acceso a datos actuales, avisa claramente que trabajas con tu conocimiento hasta tu fecha de corte y que el usuario debe verificar las cifras.

## Paso 3 — El análisis de cada inversor

Lee `references/inversores.md` para conocer los criterios concretos, umbrales y preguntas clave de cada uno. Para **cada inversor** escribe una sección con:

1. **Su filosofía en una frase.**
2. **Criterios aplicados:** una tabla o lista que compare cada criterio con el dato real de la empresa, marcando ✅ cumple / ⚠️ parcial / ❌ no cumple.
3. **Su razonamiento**, en primera persona y con su estilo (Buffett coloquial y con metáforas, Graham sobrio y matemático, Lynch práctico, Munger cortante con "invertir, siempre invertir"). Esto hace el análisis memorable, pero el contenido debe estar anclado en los datos, no en frases célebres genéricas.
4. **Veredicto:** COMPRARÍA / COMPRARÍA A MENOR PRECIO / NO COMPRARÍA, con una puntuación de 1 a 10 y, cuando aplique, el precio al que sí compraría (p. ej. el número de Graham o el precio que da un margen de seguridad razonable).

Sé honesto con el encaje: si la empresa está fuera del "círculo de competencia" de alguien (p. ej. una biotech de fase clínica para Buffett), ese es el veredicto, explicado.

## Paso 4 — Síntesis y recomendación

Termina con:

### Tabla resumen del comité
| Inversor | Enfoque | Puntuación | Veredicto |

### Dónde coinciden y dónde discrepan
Explica qué revela el desacuerdo (p. ej. "calidad excelente pero cara": los de calidad compran, los de valor esperan).

### Recomendación final
Una de estas cinco, en negrita:
- **COMPRAR** — mayoría a favor, valoración razonable, sin banderas rojas graves.
- **ACUMULAR GRADUALMENTE** — buena empresa, precio justo; entrar por tramos.
- **ESPERAR / VIGILAR** — buena empresa pero cara, o dudas que pueden aclararse; da un precio o evento que cambiaría la recomendación.
- **NO COMPRAR** — fallos de calidad, solidez o valoración que la mayoría no acepta.
- **EVITAR / VENDER** (si ya la tiene) — riesgos serios de pérdida permanente de capital.

Acompáñala de: zona de precio de entrada razonable, 3 principales motivos a favor, 3 principales riesgos, qué vigilar (catalizadores o señales para revisar la tesis) y, si el usuario dio su contexto, cómo encaja con él (tamaño de posición orientativo, horizonte).

La recomendación debe seguir lógicamente del análisis. No suavices un veredicto negativo ni infles uno positivo: la utilidad para el usuario está en la franqueza.

### Aviso
Cierra con una línea breve: es un análisis educativo basado en los principios públicos de estos inversores, no asesoramiento financiero personalizado; verificar datos y considerar la situación personal antes de invertir.

## Formato

- Responde en el idioma del usuario (por defecto, español).
- Encabezado inicial: empresa, ticker, precio, fecha de los datos y un resumen de 2–3 líneas con la recomendación (el usuario debe ver la conclusión sin scrollear).
- Luego un bloque de "Datos clave" compacto, las ocho secciones de inversores, y la síntesis.
- Si el usuario pide una versión rápida, reduce cada inversor a 2–3 líneas + veredicto, pero mantén la tabla resumen y la recomendación.
- Si el usuario pide un subconjunto de inversores o añadir otro (p. ej. Dalio, Ackman, Cathie Wood), adáptate: hay criterios de inversores opcionales al final de `references/inversores.md`.
