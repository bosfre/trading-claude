"""PNG estáticos (equity log + drawdown) de VW1 vs V10 sola vs W10 sola por temporalidad, a partir de curvas_VW1.json."""
import os, json
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "curvas_VW1.json")))
COL = {"VW1": "#257de0", "V10 sola": "#f47230", "W10 sola": "#00b894"}
BANDS = [("TRAIN", "2017-08-17", "2022-01-01"), ("VAL", "2022-01-01", "2024-01-01"), ("OOS1", "2024-01-01", "2026-01-11"), ("OOS2", "2026-01-11", "2026-10-04")]
plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#c2c2c2", "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666", "axes.spines.top": False, "axes.spines.right": False})

for tf, T in D["tf"].items():
    idx = pd.to_datetime(T["dates"])
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(12, 7.5), sharex=True, gridspec_kw={"height_ratios": [2.2, 1], "hspace": 0.08}, dpi=150)
    for ax in (a1, a2):
        for k, (lab, s, e) in enumerate(BANDS):
            if k % 2: ax.axvspan(pd.Timestamp(s), pd.Timestamp(e), color="#000000", alpha=0.035, lw=0)
        ax.grid(axis="y", color="#e7e7e7", lw=0.8); ax.set_axisbelow(True)
    for lab, s, e in BANDS:
        a1.text(pd.Timestamp(s) + pd.Timedelta(days=20), 1.0, lab, transform=a1.get_xaxis_transform(), va="bottom", fontsize=9, color="#666666")
    for nm in ("W10 sola", "V10 sola", "VW1"):
        S = T["series"][nm]; eq = np.array(S["eq"]); pk = np.maximum.accumulate(np.array(S["hi"]))
        dd = np.minimum(np.array(S["lo"]) / np.r_[1.0, pk[:-1]] - 1, 0)
        lw = 2 if nm == "VW1" else 1.4
        st = T["stats"][nm]["FULL"]
        a1.plot(idx, eq, color=COL[nm], lw=lw, label=f"{nm}  ×{eq[-1]:,.1f} · DD {st['mdd']*100:.1f} % · Calmar {st["calmar"]:.2f}".replace(".", ","))
        a2.plot(idx, dd * 100, color=COL[nm], lw=1.1 if nm != "VW1" else 1.4)
    a1.set_yscale("log"); a1.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"×{v:g}"))
    a1.set_title(f"VW1 {tf.upper()} — equity (log) y drawdown · comisión 0,08 %/lado · ETH 2017-08-17 → 2026-10-03 (backtest Python)", loc="left", fontsize=11, color="#191919", pad=18)
    h, l = a1.get_legend_handles_labels(); a1.legend(h[::-1], l[::-1], loc="upper left", frameon=False)
    a2.set_ylabel("drawdown %"); a2.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.0f} %"))
    fig.savefig(os.path.join(HERE, f"VW1_equity_dd_{tf}.png"), bbox_inches="tight", facecolor="white"); plt.close(fig)
    print("escrito", f"VW1_equity_dd_{tf}.png")
