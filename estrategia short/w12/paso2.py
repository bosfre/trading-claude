from motor import *
V = {"F1": "solo con BTC bajista", "F2": "mitad de riesgo con BTC alcista", "F3": "solo con ETH/BTC debil", "F4": "solo con ETH bajo SMA 200d",
     "X1": "stop a entrada tras +1R", "X2": "stop a entrada tras +2R", "X3": "salir a 72 h sin ganancia", "X4": "salir a 168 h sin ganancia", "X5": "salir si ruptura fallida (72 h)"}
rows = []
for base in ("W11", "W10"):
    for var in [None] + list(V):
        for tf in TFS:
            eq, tr, s = run(tf, base, var)
            for seg in ("TRAIN", "VAL", "OOS1", "DEV", "N2026", "FULL"): rows.append(dict(base=base, var=var or "base", tf=tf, tramo=seg, **met(eq, tr, seg)))
R = pd.DataFrame(rows); R.to_csv("paso2_variantes.csv", index=False)
out = []
for base in ("W11", "W10"):
    g = R[R.base == base].set_index(["var", "tf", "tramo"])
    for var in V:
        a = lambda tf, seg, k: g.loc[(var, tf, seg), k]; b = lambda tf, seg, k: g.loc[("base", tf, seg), k]
        tv = sum(a(t, "TRAIN", "calmar") > b(t, "TRAIN", "calmar") and a(t, "VAL", "calmar") > b(t, "VAL", "calmar") for t in TFS)
        rd = sum(a(t, "DEV", "ret") > b(t, "DEV", "ret") for t in TFS)
        oo = sum(a(t, "OOS1", "calmar") >= b(t, "OOS1", "calmar") - 1e-9 for t in TFS)
        out.append(dict(base=base, var=var, idea=V[var], TF_train_y_val=tv, TF_mas_rent=rd, TF_oos_no_peor=oo, PASA=tv >= 2 and rd >= 2 and oo >= 2,
                        **{f"DEV_{t}": f"{a(t,'DEV','ret'):.0f} ({a(t,'DEV','ret')-b(t,'DEV','ret'):+.0f})" for t in TFS}))
K = pd.DataFrame(out); K.to_csv("paso2_criterio.csv", index=False); pd.set_option("display.width", 250)
print(K.to_string(index=False))
for base in ("W11", "W10"):
    x = R[(R.base == base) & R.tramo.isin(["DEV", "N2026"])]
    print("\n", base); print(x.pivot_table(index="var", columns=["tramo", "tf"], values=["ret"], sort=False).round(0).to_string()); print(x.pivot_table(index="var", columns=["tramo", "tf"], values=["dd"], sort=False).round(0).to_string())
