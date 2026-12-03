"""Exporta las curvas de equity/drawdown de VW1, V10 sola y W10 sola (modelo «pine», costes x1)
a curvas_VW1.json (una muestra diaria) para el dashboard y los PNG. Reutiliza backtest_vw1/prep_vw.py sin cambios."""
import os, sys, json
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "backtest_vw1"))
import prep_vw as P  # noqa: E402

START = pd.Timestamp("2017-08-17")
out = {"tramos": {k: v for k, v in P.CUTS.items() if k in ("TRAIN", "VAL", "OOS1", "OOS2")}, "tf": {}}
for tf in P.TFS:
    runs = {"VW1": P.run(tf, True, True), "V10 sola": P.run(tf, True, False), "W10 sola": P.run(tf, False, True)}
    idx = runs["VW1"]["idx"]; i0 = int(idx.searchsorted(START))
    d = {"series": {}, "stats": {}, "anual": {}, "ops": {}}
    for nm, R in runs.items():
        e = pd.Series(R["eq"][i0:] / (R["eq"][i0 - 1] if i0 else 1.0), index=idx[i0:])
        # cierre, máximo y mínimo diario de la equity (las barras de 1h/4h se agregan a días) -> el dashboard recalcula el DD en cualquier ventana
        day = pd.DataFrame({"eq": e, "hi": e, "lo": e}).resample("D").agg({"eq": "last", "hi": "max", "lo": "min"}).dropna()
        d["dates"] = [t.strftime("%Y-%m-%d") for t in day.index]
        d["series"][nm] = {k: [float(f"{v:.5g}") for v in day[k].values] for k in ("eq", "hi", "lo")}
        d["stats"][nm] = {seg: {k: (None if (v is None or (isinstance(v, float) and not np.isfinite(v))) else float(v))
                                for k, v in (P.stats(R, seg) or {}).items() if k in ("ret", "cagr", "mdd", "calmar", "n", "win", "pf", "expo")}
                          for seg in ("FULL", "TRAIN", "VAL", "OOS1", "OOS2")}
        y = P.yearly(R); y = y[y.index >= 2017]
        d["anual"][nm] = {int(k): round(float(v), 5) for k, v in y.items()}
        tr = R["tr"]
        d["ops"][nm] = [{"in": str(idx[int(t[0])].date()), "out": str(idx[int(t[1])].date()), "lado": "L" if t[2] == 1 else "S", "ret": round(float(t[5]), 5)}
                        for t in tr if int(t[0]) >= i0]
    out["tf"][tf] = d
    s = d["stats"]["VW1"]["FULL"]
    print(tf, f"VW1 FULL ret {s['ret']*100:,.0f} % dd {s['mdd']*100:.1f} % calmar {s['calmar']:.2f} ops {s['n']:.0f}", flush=True)

with open(os.path.join(HERE, "curvas_VW1.json"), "w") as f:
    json.dump(out, f, separators=(",", ":"))
print("escrito curvas_VW1.json")
