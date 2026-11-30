"""Control: ¿el stop corto mas estrecho gana algo que no se consiga subiendo el riesgo hasta la misma caida 2017-26? (cortos W10 solos) y efecto del riesgo."""
from comun import *
from motor import met
import paso4_lib as L
def go(tf, fS=1.0, rm=1.0):
    A = P.arrays(tf); r0 = A["riskS"]; A["riskS"] = r0 * rm
    try: e, t = L.run(tf, "S", fS=fS)
    finally: A["riskS"] = r0
    return e, t
rows = []
for tf in TFS:
    for fS in (0.5, 0.67, 0.83):
        e, t = go(tf, fS); dd = met(e, t, "DEV")["dd"]
        lo, hi = 0.5, 5.0
        for _ in range(30):
            mid = (lo + hi) / 2
            if met(*go(tf, 1.0, mid), "DEV")["dd"] < dd: hi = mid
            else: lo = mid
        e2, t2 = go(tf, 1.0, lo)
        for nom, (ee, tt) in ((f"stop x{fS}", (e, t)), (f"stop actual, riesgo x{lo:.2f}", (e2, t2))):
            rows.append(dict(tf=tf, comp=fS, variante=nom, **{f"{s}_{k}": round(met(ee, tt, s)[k], 1) for s in ("DEV", "OOS1", "N2026") for k in ("ret", "dd")}))
X = pd.DataFrame(rows); X.to_csv("paso5_misma_caida.csv", index=False); pd.set_option("display.width", 250); print(X.drop(columns="comp").to_string(index=False))
print("\nVW1 completo con el riesgo de los CORTOS multiplicado (0,08 % por lado)")
rows = []
for rm in (0.5, 1.0, 1.25, 1.5):
    for tf in TFS:
        R = P.run(tf, riskS=P.arrays(tf)["riskS"] * rm); e = pd.Series(R["eq"], index=R["idx"]); tr = R["tr"]
        t = pd.DataFrame(dict(tx=R["idx"][tr[:, 1].astype(int)], ret=tr[:, 5]))
        for s in ("FULL", "OOS1", "N2026"): m = met(e, t, s); rows.append(dict(riesgo_cortos=rm, tf=tf, tramo=s, ret=m["ret"], dd=m["dd"]))
Y = pd.DataFrame(rows); Y.to_csv("paso5_riesgo_cortos_VW1.csv", index=False)
print(Y.pivot_table(index="riesgo_cortos", columns=["tramo", "tf"], values="ret").round(0).T.to_string()); print(Y.pivot_table(index="riesgo_cortos", columns=["tramo", "tf"], values="dd").round(0).T.to_string())
