# practica_puntos_histogramas.R — Práctica guiada 4b-bis (R)
# Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_puntos_histogramas.R
#
# Requiere: ggplot2, dplyr.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

library(ggplot2)
library(dplyr)

AZUL <- "#205080"
ORO <- "#8a6d1f"

guardar <- function(p, nombre, width = 7, height = 4.2) {
  ggsave(file.path("figuras", paste0(nombre, ".png")), p,
    width = width, height = height, dpi = 150, bg = "white"
  )
}

# TODO 0: carpeta de salida
dir.create("figuras", showWarnings = FALSE)

# TODO 1: carga e inspección ------------------------------------------------
ventas <- read.csv("data/ventas_express.csv")
str(ventas)
print(head(ventas))

# TODO 2: tablas resumen ----------------------------------------------------
resumir <- function(datos) {
  datos |>
    summarise(
      n = n(), media = mean(ventas), mediana = median(ventas),
      desv = sd(ventas), minimo = min(ventas), maximo = max(ventas),
      .groups = "drop"
    )
}
resumen_tienda <- ventas |>
  group_by(tienda) |>
  resumir() |>
  arrange(desc(mediana))
resumen_tipo <- ventas |>
  group_by(tipo_dia) |>
  resumir()
print(as.data.frame(resumen_tienda))
print(as.data.frame(resumen_tipo))

stopifnot(
  nrow(ventas) == 120,
  all(resumen_tienda$n == 30),
  sum(ventas$tipo_dia == "Laborable") == 80,
  sum(ventas$tipo_dia == "Fin de semana") == 40
)

# TODO 3: factores ordenados ------------------------------------------------
ventas$tienda <- factor(ventas$tienda, levels = resumen_tienda$tienda)
ventas$tipo_dia <- factor(ventas$tipo_dia, levels = c("Laborable", "Fin de semana"))
colores <- c("Laborable" = AZUL, "Fin de semana" = ORO)

# Marca de la mediana por tienda (se usa en el TODO 4)
marca_mediana <- stat_summary(
  fun = median, fun.min = median, fun.max = median,
  geom = "errorbar", width = 0.5, color = ORO, linewidth = 1
)

# TODO 4: puntos por tienda -------------------------------------------------
p <- ggplot(ventas, aes(x = tienda, y = ventas)) +
  geom_jitter(
    position = position_jitter(width = 0.16, height = 0, seed = 7),
    alpha = 0.65, color = AZUL
  ) +
  marca_mediana +
  labs(
    title = "Ventas diarias por tienda", subtitle = "Segmento dorado: mediana",
    x = "Tienda", y = "Ventas diarias (USD)"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p, "puntos_ventas_tienda")

# TODO 5: puntos por tipo de día --------------------------------------------
p <- ggplot(ventas, aes(x = tienda, y = ventas, color = tipo_dia)) +
  geom_jitter(position = position_jitter(width = 0.16, height = 0, seed = 7), alpha = 0.7) +
  scale_color_manual(values = colores) +
  labs(
    title = "Ventas diarias por tienda y tipo de día", x = "Tienda",
    y = "Ventas diarias (USD)", color = "Tipo de día"
  ) +
  coord_cartesian(ylim = c(0, 4000)) +
  theme_minimal()
guardar(p, "puntos_ventas_tipo_dia")

# TODO 6: histogramas de 10 y 40 intervalos ---------------------------------
limites <- range(ventas$ventas)
# Cortes explícitos: exactamente b intervalos, iguales a los de Python
cortes <- function(b) seq(limites[1], limites[2], length.out = b + 1)

histograma <- function(b) {
  ggplot(ventas, aes(x = ventas)) +
    geom_histogram(breaks = cortes(b), closed = "left", fill = AZUL, color = "white") +
    labs(
      title = paste0("Distribución de ventas diarias (", b, " intervalos)"),
      x = "Ventas diarias (USD)", y = "Días"
    ) +
    coord_cartesian(xlim = c(0, 4000)) +
    theme_minimal()
}
guardar(histograma(10), "hist_bins10")
guardar(histograma(40), "hist_bins40")

# TODO 7: 20 intervalos con media y mediana ---------------------------------
media <- mean(ventas$ventas)
mediana <- median(ventas$ventas)
p <- histograma(20) +
  geom_vline(xintercept = media, color = ORO, linewidth = 1) +
  geom_vline(xintercept = mediana, linetype = "dashed", linewidth = 1) +
  labs(subtitle = sprintf(
    "Línea dorada: media (%.0f USD). Línea discontinua: mediana (%.0f USD).",
    media, mediana
  ))
guardar(p, "hist_bins20")

# TODO 8: histograma por tipo de día ----------------------------------------
medianas_tipo <- ventas |>
  group_by(tipo_dia) |>
  summarise(mediana = median(ventas), .groups = "drop")
# Altura mínima de 30; crece si algún intervalo tiene más días, para no cortar barras
alto <- max(30, sapply(split(ventas$ventas, ventas$tipo_dia), function(v) {
  max(hist(v, breaks = cortes(20), right = FALSE, plot = FALSE)$counts)
}))

p <- ggplot(ventas, aes(x = ventas, fill = tipo_dia)) +
  geom_histogram(breaks = cortes(20), closed = "left", color = "white", show.legend = FALSE) +
  geom_vline(data = medianas_tipo, aes(xintercept = mediana), linetype = "dashed") +
  facet_wrap(~tipo_dia, ncol = 2) +
  scale_fill_manual(values = colores) +
  labs(
    title = "Ventas diarias según el tipo de día", subtitle = "Línea discontinua: mediana",
    x = "Ventas diarias (USD)", y = "Días"
  ) +
  coord_cartesian(xlim = c(0, 4000), ylim = c(0, alto)) +
  theme_minimal()
guardar(p, "hist_por_tipo_dia", width = 9.2, height = 4)

# TODO 9: verificación final ------------------------------------------------
for (b in c(10, 20, 40)) {
  h <- hist(ventas$ventas,
    breaks = cortes(b), right = FALSE,
    include.lowest = TRUE, plot = FALSE
  )
  cat("\n", b, " intervalos: ", paste(h$counts, collapse = " "),
    " (total ", sum(h$counts), ")\n",
    sep = ""
  )
}
columnas <- c("fecha", "tienda", "ventas")
cat("\n3 valores más bajos:\n")
print(head(ventas[order(ventas$ventas), columnas], 3), row.names = FALSE)
cat("\n3 valores más altos:\n")
print(head(ventas[order(-ventas$ventas), columnas], 3), row.names = FALSE)

esperados <- file.path("figuras", paste0(c(
  "puntos_ventas_tienda", "puntos_ventas_tipo_dia",
  "hist_bins10", "hist_bins40", "hist_bins20", "hist_por_tipo_dia"
), ".png"))
stopifnot(all(file.exists(esperados)))
cat("\nConfirmado: 6 gráficos en figuras/\n")

cat("Listo: revisa los gráficos en figuras/\n")
