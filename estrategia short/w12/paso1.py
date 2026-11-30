from motor import *
# control: el motor nuevo sin variantes reproduce backtest_w11 en las cifras publicadas (CSV hasta 2026-01-06)
for ver in ("W10", "W11"):
    for tf in TFS:
        eq, tr, s = run(tf, ver); m = met(eq, tr, "DEV"); print("control", ver, tf, f"{m['ret']:.1f} % dd {m['dd']:.1f} n {m['n']}")
rows = []
for ver in ("W10", "W11"):
    for tf in TFS:
        eq, tr, s = run(tf, ver)
        for seg in SEG: rows.append(dict(ver=ver, tf=tf, tramo=seg, **met(eq, tr, seg)))
R = pd.DataFrame(rows); R.to_csv("paso1_W10_W11.csv", index=False)
print(R[R.tramo.isin(["TRAIN", "VAL", "OOS1", "N2026", "FULL"])].round(2).to_string(index=False))
