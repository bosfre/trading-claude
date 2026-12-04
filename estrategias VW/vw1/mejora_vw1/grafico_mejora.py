"""Equity 2024-01 -> 2026-11 de VW1 en ETH por temporalidad y de la cartera M1 (1/3 en cada una)."""
import numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
import comun as C, mejora as M
grid = pd.date_range("2017-08-17 05:00", "2026-11-30 20:00", freq="h")
cur = {tf: M.hourly(M.run("ETH", tf), tf, grid) for tf in C.TFS}
a = pd.Timestamp("2024-01-01"); n = {tf: e[e.index > a] / e[e.index <= a].iloc[-1] for tf, e in cur.items()}
port = sum(n.values()) / 3
COL = {"1h": "#257de0", "4h": "#f47230", "1d": "#00b894"}; TXT, TXT2 = "#191919", "#666666"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": "#d9d9d9", "xtick.color": TXT2, "ytick.color": TXT2})
fig, ax = plt.subplots(figsize=(11, 5))
for tf, e in n.items():
    ax.plot(e.index, (e - 1) * 100, color=COL[tf], lw=1.4)
    ax.annotate(f"ETH {tf.upper()}  {(e.iloc[-1]-1)*100:+.0f} %", (e.index[-1], (e.iloc[-1] - 1) * 100), xytext=(6, 0), textcoords="offset points", va="center", color=TXT, fontsize=9)
ax.plot(port.index, (port - 1) * 100, color=TXT, lw=2.4)
ax.annotate(f"Cartera M1 (1/3 cada una)  {(port.iloc[-1]-1)*100:+.0f} %", (port.index[-1], (port.iloc[-1] - 1) * 100), xytext=(6, 0), textcoords="offset points", va="center", color=TXT, fontsize=9, fontweight="bold")
ax.axhline(0, color="#d9d9d9", lw=.8); ax.grid(axis="y", color="#eeeeee", lw=.6)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.set_ylabel("rentabilidad acumulada desde 2024-01-01 (%)", color=TXT2)
ax.set_xlim(n["1h"].index[0], n["1h"].index[-1] + pd.Timedelta(days=330))
ax.set_title("VW1 en ETH, 2024-01 → 2026-11, costes 0,06 % + 0,06 %: cada temporalidad y la cartera de las tres", loc="left", color=TXT, fontsize=10.5)
ax.set_xticks(pd.date_range("2024-01-01", "2026-10-01", freq="6MS"))
fig.tight_layout(); fig.savefig(C.HERE + "/grafico_mejora.png", dpi=150); print("ok")
