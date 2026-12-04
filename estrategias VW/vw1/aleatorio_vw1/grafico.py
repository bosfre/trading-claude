"""Gráfico: Calmar OOS (2024-01 -> 2026-10) de VW1 real frente a la nube de 1.000 simulaciones al azar, por prueba y temporalidad."""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
S = pd.read_csv(os.path.join(HERE, "simulaciones_aleatorio.csv.gz"), dtype={"prueba": str})
R = pd.read_csv(os.path.join(HERE, "resumen_aleatorio.csv"), dtype={"prueba": str})
ORD = ["1a", "1b", "1c", "4a", "4b", "4c", "2a", "2b", "2c", "3"]
DESC = R.drop_duplicates("prueba").set_index("prueba")["descripcion"]
BLUE, GRAY, LGRAY, TXT, TXT2 = "#257de0", "#8c8c8c", "#d9d9d9", "#191919", "#666666"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": LGRAY, "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2})

fig, axs = plt.subplots(1, 3, figsize=(13, 5.6), sharey=True)
for ax, tf in zip(axs, ("1h", "4h", "1d")):
    for y, t in enumerate(ORD):
        v = S[(S.tf == tf) & (S.prueba == t) & (S.tramo == "OOS")].calmar.dropna().values
        p5, p50, p95 = np.percentile(v, [5, 50, 95])
        ax.plot([p5, p95], [y, y], color=LGRAY, lw=7, solid_capstyle="round", zorder=1)
        ax.plot([p50, p50], [y - .28, y + .28], color=GRAY, lw=2, zorder=2)
        r = R[(R.tf == tf) & (R.prueba == t) & (R.tramo == "OOS")].iloc[0]
        ax.scatter([r.calmar_real], [y], s=46, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
        ax.text(ax.get_xlim()[1] if False else 3.9, y, f"{r.calmar_percentil_real:.0f}", va="center", ha="right", color=TXT, fontsize=8.5)
    for yy in (2.5, 5.5, 8.5): ax.axhline(yy, color=LGRAY, lw=.6)
    ax.axvline(0, color=LGRAY, lw=.8)
    ax.set_xlim(-1.2, 4.0); ax.set_title(tf.upper(), color=TXT, fontsize=11, loc="left")
    ax.set_xlabel("Calmar OOS (rentabilidad anual / caída máxima)")
    ax.text(3.9, -0.9, "percentil", ha="right", color=TXT2, fontsize=8)
    ax.grid(axis="x", color="#eeeeee", lw=.6); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
axs[0].set_yticks(range(len(ORD))); axs[0].set_yticklabels([f"{t}  {DESC[t]}" for t in ORD]); axs[0].invert_yaxis()
fig.suptitle("VW1 real (punto azul) frente a 1.000 versiones al azar: barra gris = 90 % central del azar, raya = mediana.\n"
             "Número a la derecha = % de simulaciones al azar peores que VW1. Tramo 2024-01 → 2026-10, costes 0,06 % + 0,06 %.",
             x=0.01, ha="left", fontsize=10, color=TXT)
fig.tight_layout(rect=(0, 0, 1, .93))
fig.savefig(os.path.join(HERE, "grafico_aleatorio_OOS.png"), dpi=150)
print("grafico_aleatorio_OOS.png")
