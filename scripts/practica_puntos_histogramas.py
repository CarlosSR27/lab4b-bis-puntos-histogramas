# practica_puntos_histogramas.py — Práctica guiada 4b-bis (Python)
# Ejecuta desde la raíz del repositorio:
#   python scripts/practica_puntos_histogramas.py
#
# Requiere: pandas, numpy, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - un punto por observación (día de una tienda), no promedios;
#   - jitter pequeño y reproducible para evitar superposición;
#   - título que diga qué se muestra y ejes con unidades;
#   - histogramas comparables: mismos límites y misma escala;
#   - bins elegidos con criterio y justificados con los conteos;
#   - gráficos guardados como archivo en figuras/.

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

AZUL, ORO = "#205080", "#8a6d1f"
SALIDA = Path("figuras")
SALIDA.mkdir(exist_ok=True)


def guardar(fig, nombre):
    """Guarda la figura como PNG y libera la memoria."""
    fig.tight_layout()
    fig.savefig(SALIDA / f"{nombre}.png", dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    # ------------------------------------------------------------------
    # TODO 1: Carga e inspección de datos
    # ------------------------------------------------------------------
    ventas = pd.read_csv("data/ventas_express.csv")
    print("Shape:", ventas.shape)
    print("\nTipos de datos:")
    print(ventas.dtypes)
    print("\nPrimeras filas:")
    print(ventas.head())

    # ------------------------------------------------------------------
    # TODO 2: Tablas resumen por tienda y tipo de día
    # ------------------------------------------------------------------
    medidas = ["count", "mean", "median", "std", "min", "max"]
    resumen_tienda = ventas.groupby("tienda")["ventas"].agg(medidas)
    resumen_tipo = ventas.groupby("tipo_dia")["ventas"].agg(medidas)
    print("Resumen por tienda:")
    print(resumen_tienda.round(2))
    print("\nResumen por tipo de día:")
    print(resumen_tipo.round(2))

    # Verificaciones pedidas
    assert len(ventas) == 120, "Se esperaban 120 registros"
    assert (resumen_tienda["count"] == 30).all(), "Se esperaban 30 registros por tienda"
    assert resumen_tipo.loc["Laborable", "count"] == 80, "Se esperaban 80 laborables"
    assert resumen_tipo.loc["Fin de semana", "count"] == 40, "Se esperaban 40 de fin de semana"
    print("\nVerificado: 120 registros, 30 por tienda, 80 laborables y 40 de fin de semana.")

    # ------------------------------------------------------------------
    # TODO 3: Gráfico de puntos por tienda
    # ------------------------------------------------------------------
    medianas = ventas.groupby("tienda")["ventas"].median().sort_values(ascending=False)
    orden = list(medianas.index)
    x = ventas["tienda"].map({tienda: i for i, tienda in enumerate(orden)}).to_numpy()
    rng = np.random.default_rng(7)
    jitter = rng.uniform(-0.16, 0.16, size=len(ventas))

    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.scatter(x + jitter, ventas["ventas"], color=AZUL, alpha=0.65)
    ax.hlines(medianas.values, np.arange(len(orden)) - 0.25, np.arange(len(orden)) + 0.25,
              color=ORO, linewidth=3, zorder=3)
    ax.set_xticks(range(len(orden)), orden)
    ax.set(title="Ventas diarias por tienda", xlabel="Tienda",
           ylabel="Ventas diarias (USD)", ylim=(0, 4000))
    ax.legend(handles=[Line2D([], [], color=ORO, linewidth=3, label="Mediana")])
    guardar(fig, "puntos_ventas_tienda")

    # ------------------------------------------------------------------
    # TODO 4: Puntos coloreados por tipo de día
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 4.2))
    for tipo, color in [("Laborable", AZUL), ("Fin de semana", ORO)]:
        filtro = (ventas["tipo_dia"] == tipo).to_numpy()
        ax.scatter(x[filtro] + jitter[filtro], ventas.loc[filtro, "ventas"],
                   color=color, alpha=0.7, label=tipo)
    ax.set_xticks(range(len(orden)), orden)
    ax.set(title="Ventas diarias por tienda y tipo de día", xlabel="Tienda",
           ylabel="Ventas diarias (USD)", ylim=(0, 4000))
    ax.legend(title="Tipo de día")
    guardar(fig, "puntos_ventas_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 5: Histogramas de 10 y 40 intervalos
    # ------------------------------------------------------------------
    limites = (ventas["ventas"].min(), ventas["ventas"].max())
    for bins in (10, 40):
        fig, ax = plt.subplots(figsize=(7, 4.2))
        ax.hist(ventas["ventas"], bins=bins, range=limites, color=AZUL, edgecolor="white")
        ax.set(title=f"Distribución de ventas diarias ({bins} intervalos)",
               xlabel="Ventas diarias (USD)", ylabel="Días", xlim=(0, 4000))
        guardar(fig, f"hist_bins{bins}")

    # ------------------------------------------------------------------
    # TODO 6: Histograma de 20 intervalos con media y mediana
    # ------------------------------------------------------------------
    media = ventas["ventas"].mean()
    mediana = ventas["ventas"].median()
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.hist(ventas["ventas"], bins=20, range=limites, color=AZUL, edgecolor="white")
    ax.axvline(media, color=ORO, linewidth=2, label=f"Media: {media:.0f} USD")
    ax.axvline(mediana, color="black", linestyle="--", linewidth=2,
               label=f"Mediana: {mediana:.0f} USD")
    ax.set(title="Distribución de ventas diarias (20 intervalos)",
           xlabel="Ventas diarias (USD)", ylabel="Días", xlim=(0, 4000))
    ax.legend()
    guardar(fig, "hist_bins20")

    # ------------------------------------------------------------------
    # TODO 7: Histograma por tipo de día
    # ------------------------------------------------------------------
    fig, axes = plt.subplots(1, 2, sharex=True, sharey=True, figsize=(9.2, 4))
    for ax, (tipo, color) in zip(axes, [("Laborable", AZUL), ("Fin de semana", ORO)]):
        datos = ventas.loc[ventas["tipo_dia"] == tipo, "ventas"]
        ax.hist(datos, bins=20, range=limites, color=color, edgecolor="white")
        ax.axvline(datos.median(), color="black", linestyle="--",
                   label=f"Mediana: {datos.median():.0f} USD")
        ax.set(title=tipo, xlabel="Ventas diarias (USD)", xlim=(0, 4000))
        ax.legend()
    axes[0].set_ylabel("Días")
    fig.suptitle("Ventas diarias según el tipo de día")
    guardar(fig, "hist_por_tipo_dia")

    # ------------------------------------------------------------------
    # TODO 8: Verificación final
    # ------------------------------------------------------------------
    for bins in (10, 20, 40):
        conteos, bordes = np.histogram(ventas["ventas"], bins=bins, range=limites)
        print(f"\n{bins} intervalos (ancho {bordes[1] - bordes[0]:.1f} USD):")
        print(conteos.tolist(), "-> total", conteos.sum())

    columnas = ["fecha", "tienda", "ventas"]
    print("\n3 valores más bajos:")
    print(ventas.nsmallest(3, "ventas")[columnas].to_string(index=False))
    print("\n3 valores más altos:")
    print(ventas.nlargest(3, "ventas")[columnas].to_string(index=False))

    esperados = ["puntos_ventas_tienda", "puntos_ventas_tipo_dia", "hist_bins10",
                 "hist_bins40", "hist_bins20", "hist_por_tipo_dia"]
    faltan = [n for n in esperados if not (SALIDA / f"{n}.png").exists()]
    assert not faltan, f"Faltan gráficos: {faltan}"
    print(f"\nConfirmado: los {len(esperados)} gráficos están en {SALIDA}/")

    print(f"Listo: revisa los gráficos en {SALIDA}/")


if __name__ == "__main__":
    main()
