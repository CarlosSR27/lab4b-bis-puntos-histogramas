# Informe — Puntos e histogramas: el piloto Express (Práctica 4b-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 10/12/2026

## Resumen ejecutivo

> **Lo esencial**
>
> Las ventas diarias por tienda forman **dos grupos**: laborables (mediana 1 574 USD) y fines de semana (mediana 2 470 USD, **57 % más**). La mediana global (1 732 USD) no describe bien a ninguno. Antes de escalar el formato conviene planificar ambos tipos de día por separado y aclarar los días atípicos.

## 1. Datos y verificación

| Verificación | Resultado |
|---|---|
| Registros totales | 120 |
| Tiendas | 4 (Cumbayá, El Batán, El Inca, Samborondón) |
| Días por tienda | 30 |
| Días laborables | 80 |
| Días de fin de semana | 40 |
| Valores faltantes | 0 |

Se cumple 4 tiendas × 30 días = 120 y 80 + 40 = 120. Como todas las tiendas cubren los mismos días, sus diferencias no se deben a que una tenga más fines de semana u opere en otras fechas.

## 2. Tabla resumen

### Por tienda

| Tienda | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---|---|---|---|---|---|
| Samborondón | 30 | 2 115 | 1 858 | 547 | 1 566 | 3 781 |
| Cumbayá | 30 | 1 999 | 1 780 | 457 | 1 445 | 2 738 |
| El Inca | 30 | 1 789 | 1 590 | 440 | 1 274 | 2 558 |
| El Batán | 30 | 1 570 | 1 482 | 503 | 320 | 2 472 |

### Por tipo de día

| Tipo de día | n | Media (USD) | Mediana (USD) | Desv. est. (USD) | Mín. (USD) | Máx. (USD) |
|---|---|---|---|---|---|---|
| Laborable | 80 | 1 583 | 1 574 | 243 | 1 025 | 2 534 |
| Fin de semana | 40 | 2 439 | 2 470 | 473 | 320 | 3 781 |
| **Todos** | 120 | 1 868 | 1 732 | 526 | 320 | 3 781 |

**Samborondón** tiene la mediana más alta (1 858 USD). Las medianas de laborable y fin de semana se separan **897 USD**. La **mediana** es más estable frente a atípicos: en El Batán, al quitar el día de 320 USD la media pasa de 1 570 a 1 613 USD, mientras la mediana casi no cambia.

## 3. Gráfico de puntos

![Figura 1. Ventas diarias por tienda, con la mediana marcada.](figuras/puntos_ventas_tienda.png)

*Figura 1. Ventas diarias por tienda, con la mediana marcada.*

De un vistazo, Samborondón y Cumbayá venden más que El Inca y El Batán. La mayoría de puntos se concentra bajo y cerca de la mediana, con un segundo grupo más arriba. Se separan los 320 USD de El Batán y los 3 377 y 3 781 USD de Samborondón.

![Figura 2. Ventas diarias por tienda y tipo de día.](figuras/puntos_ventas_tipo_dia.png)

*Figura 2. Ventas diarias por tienda y tipo de día.*

El color explica los dos grupos: en las cuatro tiendas el fin de semana (medianas de 2 216 a 2 622 USD) queda sobre los laborables (1 327 a 1 770 USD). Rompen el patrón el fin de semana de 320 USD y un laborable de 2 534 USD en Cumbayá.

## 4. Histogramas y elección de intervalos

Los tres histogramas usan los mismos límites: de 320 a 3 781 USD.

![Figura 3. 10 intervalos (ancho 346 USD).](figuras/hist_bins10.png)

*Figura 3. 10 intervalos (ancho 346 USD).*

![Figura 4. 40 intervalos (ancho 87 USD).](figuras/hist_bins40.png)

*Figura 4. 40 intervalos (ancho 87 USD).*

![Figura 5. 20 intervalos (ancho 173 USD), con media y mediana.](figuras/hist_bins20.png)

*Figura 5. 20 intervalos (ancho 173 USD), con media y mediana.*

| Bins | Lectura | Problema |
|---|---|---|
| 10 | Se ven la concentración central y un segundo grupo (conteos 42, 23, 11, 25). | Intervalos anchos: el valle entre grupos queda suavizado. |
| 20 | Dos picos (26 y 15 días) separados por un valle (4) y extremos aislados. | Quedan intervalos vacíos en las colas. |
| 40 | Mucho detalle local. | Saltos irregulares (9, 1, 15) que son ruido y confunden la forma. |

**Bins elegidos: 20.** Justificación con conteos: 1, 0, 0, 0, 4, 12, 16, **26**, 13, 10, **4**, 7, **15**, 10, 0, 0, 0, 1, 0, 1 (total 120). Muestran el pico principal (1 531 a 1 704 USD), el valle (2 051 a 2 224 USD) y el segundo pico (2 397 a 2 570 USD) sin fragmentarlos.

La **media (1 868 USD)** está a la derecha de la **mediana (1 732 USD)**. Se separan porque los fines de semana y los valores muy altos alargan la cola derecha y arrastran la media; la mediana depende solo de la posición central.

## 5. Histograma por tipo de día

![Figura 6. Dos paneles con los mismos 20 intervalos y la misma escala.](figuras/hist_por_tipo_dia.png)

*Figura 6. Dos paneles con los mismos 20 intervalos y la misma escala.*

Por separado, cada grupo tiene **un solo pico**: los laborables son compactos (mediana 1 574, desv. 243) y los fines de semana están más arriba y dispersos (mediana 2 470, desv. 473), con valores extremos a ambos lados. La bimodalidad general **resulta de mezclar dos grupos**, no es propia de cada tipo de día.

La diferencia se asocia al número de clientes: 66 en promedio en fin de semana frente a 43 en laborables, con un consumo medio por cliente casi igual (37,4 y 37,5 USD).

## 6. Días atípicos

| Fecha | Día | Tienda | Tipo de día | Ventas (USD) | Explicación plausible |
|---|---|---|---|---|---|
| 15/11/2026 | Domingo | El Batán | Fin de semana | 320 | Mínimo. Cierre parcial o corte de servicio: solo 8 clientes, con consumo por cliente normal (40 USD). |
| 21/11/2026 | Sábado | Samborondón | Fin de semana | 3 781 | Máximo. Promoción o aniversario: 103 clientes. |
| 06/11/2026 | Viernes | Cumbayá | Laborable | 2 534 | Laborable más alto. Promoción o evento cercano: 62 clientes. |
| 01/11/2026 | Domingo | Samborondón | Fin de semana | 3 377 | Fin de semana del feriado del 2 y 3 de noviembre: 94 clientes. |

El valor de 2 534 USD parece normal en el total (está cerca del segundo pico), pero es muy atípico entre los laborables, cuya mediana es 1 574 USD. Por eso cada dato debe compararse con su grupo. El archivo no registra causas: estas explicaciones son hipótesis por confirmar, y también debe descartarse un error de registro.

## 7. Interpretación para gerencia

> **Recomendación**
>
> Las ventas se concentran en dos niveles: cerca de 1 600 USD en laborables y 2 450 USD en fines de semana; se salen del patrón sobre todo el 15/11 (El Batán), el 21/11 (Samborondón) y el 06/11 (Cumbayá). Antes de escalar, gerencia debería **confirmar la causa de esos días**, fijar metas, inventario y personal por tipo de día, y revisar por qué El Batán vende menos.
