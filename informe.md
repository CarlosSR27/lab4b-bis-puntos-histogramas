# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** ___/___/2026

## Resumen ejecutivo

*Escribe 3–4 líneas: cómo se distribuyen las ventas del piloto, qué diferencia hay entre laborables y fines de semana y qué debería saber gerencia antes de escalar el formato.*

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | |
| Tiendas | |
| Días por tienda | |
| Días laborables | |
| Días de fin de semana | |
| Valores faltantes | |

*Verifica en voz alta: 4 tiendas × 30 días = 120; 80 laborables + 40 de fin de semana = 120. Escribe 1–2 líneas: ¿qué permite comparar que todas las tiendas tengan la misma cobertura?*

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| | | | | | | |
| | | | | | | |
| | | | | | | |
| | | | | | | |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---:|---:|---:|---:|---:|---:|
| Laborable | | | | | | |
| Fin de semana | | | | | | |
| **Todos** | | | | | | |

*Escribe 2–3 líneas: ¿qué tienda tiene la mediana más alta? ¿Cuánto se separan las medianas de laborable y fin de semana? ¿Qué medida es más estable frente a los días atípicos: media o mediana?*

## 3. Gráfico de puntos

*Incluye los dos gráficos: puntos por tienda (con la mediana marcada) y puntos coloreados por tipo de día. Para cada uno, 2–3 líneas: qué se ve de un vistazo, dónde se concentran los puntos y qué valores se separan del resto.*

**Reglas que debes aplicar:** un punto por observación · jitter reproducible · transparencia · tiendas ordenadas por mediana · título que diga qué se muestra · ejes con unidades.

## 4. Histogramas y elección de intervalos

*Incluye los tres histogramas (10, 20 y 40 bins) con los mismos límites. Completa la comparación:*

| Bins | Lectura | Problema |
|---:|---|---|
| 10 | | |
| 20 | | |
| 40 | | |

**Bins elegidos:** ____ · **Justificación con conteos:** ______________________________________________.

*Escribe 2–3 líneas: ¿dónde está la media y dónde la mediana? ¿Por qué se separan?*

## 5. Histograma por tipo de día

*Incluye el gráfico de dos paneles (mismos bins y misma escala). Responde en 3–4 líneas: ¿qué forma tiene cada grupo por separado? ¿La forma bimodal del histograma general es una propiedad de los días o el resultado de mezclar dos grupos?*

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---:|---|
| | | | | | |
| | | | | | |
| | | | | | |

*Incluye al menos el mínimo, el máximo y el laborable más alto. Verifica la fecha en el calendario del período (24/10–22/11/2026). Para cada valor extremo, propone una causa operativa (cierre, promoción, aniversario, error de registro). Explica por qué un valor puede parecer normal en el total y ser atípico dentro de su grupo.*

## 7. Interpretación para gerencia

*Responde en 3–4 líneas: ¿cómo se distribuyen las ventas diarias del piloto, qué días se salen del patrón y qué debería hacer gerencia con esta información antes de escalar el formato?*

## Checklist antes de entregar

- [ ] Las verificaciones cierran en 120, 30 por tienda y 80/40 por tipo.
- [ ] La tabla resumen tiene n, media, mediana, desviación, mínimo y máximo.
- [ ] Los puntos muestran **una observación por día**, no promedios.
- [ ] El jitter es pequeño y no inventa categorías.
- [ ] Los tres histogramas usan los mismos límites.
- [ ] Los bins elegidos están justificados con los conteos.
- [ ] El histograma por tipo de día usa los mismos bins y escala en ambos paneles.
- [ ] Hay tres días atípicos con fecha y explicación plausible.
- [ ] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [ ] El código corre desde la raíz del repositorio y guarda los gráficos en `figuras/`.
