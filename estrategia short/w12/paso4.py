from paso4_lib import *
print("stop del largo activo en la 1a vela o no (Pine) :")
for tf in TFS:
    for fb in (0.0, 1.0):
        e, t = run(tf, "L", fbL=fb); m = met(e, t, "FULL"); print(f"  {tf} {'activo desde la entrada' if fb else 'desde el cierre de la 1a vela (Pine)'}: {m['ret']:.0f} % / {m['dd']:.1f} % peor op {t.ret.min()*100:.1f} %")
VL = [("actual", {})] + [(f"ATR x{f:g}", dict(kL=5 * f)) for f in (.5, .67, .83, 1.2, 1.4)] + [(f"fijo {p} %", dict(fixL=p / 100)) for p in (2, 3, 5, 8, 12)]
VS = [("actual", {})] + [(f"ATR x{f:g}", dict(fS=f)) for f in (.5, .67, .83, 1.2, 1.4)] + [(f"fijo {p} %", dict(fixS=p / 100)) for p in (2, 3, 5, 8, 12)]
rows = []
for side, V in (("L", VL), ("S", VS)):
    for n, kw in V:
        for tf in TFS:
            e, t = run(tf, side, **kw)
            for seg in ("TRAIN", "VAL", "OOS1", "DEV", "N2026", "FULL"): rows.append(dict(lado=side, var=n, tf=tf, tramo=seg, peor=t.ret.min() * 100, **met(e, t, seg)))
R = pd.DataFrame(rows); R.to_csv("paso4_stop_inicial.csv", index=False); pd.set_option("display.width", 250)
for side in "LS":
    g = R[R.lado == side].set_index(["var", "tf", "tramo"]); out = []
    for n, _ in (VL if side == "L" else VS):
        a = lambda t, s, k: g.loc[(n, t, s), k]; b = lambda t, s, k: g.loc[("actual", t, s), k]
        d = dict(var=n)
        if n != "actual":
            d["PASA"] = (sum(a(t, "TRAIN", "calmar") > b(t, "TRAIN", "calmar") and a(t, "VAL", "calmar") > b(t, "VAL", "calmar") for t in TFS) >= 2 and
                         sum(a(t, "DEV", "ret") > b(t, "DEV", "ret") for t in TFS) >= 2 and sum(a(t, "OOS1", "calmar") >= b(t, "OOS1", "calmar") for t in TFS) >= 2)
        for t in TFS:
            d[f"{t} 2017-26"] = f"{a(t,'FULL','ret'):.0f}/{a(t,'FULL','dd'):.0f} ac{a(t,'FULL','win'):.0f}"
            d[f"{t} 2026"] = f"{a(t,'N2026','ret'):.0f}/{a(t,'N2026','dd'):.0f}"
        out.append(d)
    print("\nLARGOS" if side == "L" else "\nCORTOS (W10)"); print(pd.DataFrame(out).to_string(index=False))
