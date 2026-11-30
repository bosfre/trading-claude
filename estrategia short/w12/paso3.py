"""Robustez de X5 (la unica que pasa sobre W11): horas, costes, otras monedas, ano a ano."""
from motor import *
rows = []
print("sensibilidad a las horas (rent. DEV / VAL / OOS1, diferencia con la base en puntos)")
for base in ("W11", "W10"):
    ref = {(tf, seg): met(*run(tf, base)[:2], seg)["ret"] for tf in TFS for seg in ("TRAIN", "VAL", "OOS1", "DEV", "N2026")}
    for hrs in (24, 48, 72, 96, 120, 168):
        line = []
        for tf in TFS:
            eq, tr, _ = run(tf, base, "X5", params={"fb": hrs})
            d = {seg: met(eq, tr, seg)["ret"] - ref[(tf, seg)] for seg in ("TRAIN", "VAL", "OOS1", "DEV", "N2026")}
            rows.append(dict(base=base, horas=hrs, tf=tf, salidas_fallida=int((tr.why == "fallida").sum()), **{"d_" + k: v for k, v in d.items()}))
            line.append(f"{tf}: DEV {d['DEV']:+.0f} TRAIN {d['TRAIN']:+.0f} VAL {d['VAL']:+.0f} OOS1 {d['OOS1']:+.0f} 2026 {d['N2026']:+.1f} ({rows[-1]['salidas_fallida']} sal.)")
        print(base, hrs, "h |", " | ".join(line))
pd.DataFrame(rows).to_csv("paso3_sensibilidad_X5.csv", index=False)
print("\ncostes x2 / x3 (rent. DEV)")
for cm in (2, 3):
    for tf in TFS:
        a = met(*run(tf, "W11", cost_mult=cm)[:2], "DEV"); b = met(*run(tf, "W11", "X5", cost_mult=cm)[:2], "DEV")
        print(f"x{cm} {tf}: W11 {a['ret']:.0f} -> X5 {b['ret']:.0f}")
print("\notras monedas (rent. / caida, 2017-> 2026-01)")
for a in ("BTC", "DOGE"):
    for tf in TFS:
        try:
            for base in ("W10", "W11"):
                x = met(*run(tf, base, asset=a)[:2], "DEV"); y = met(*run(tf, base, "X5", asset=a)[:2], "DEV")
                print(f"{a} {tf} {base}: {x['ret']:.0f} / {x['dd']:.0f} -> X5 {y['ret']:.0f} / {y['dd']:.0f}")
        except KeyError as e: print(a, tf, "sin datos", e)
