"""Controles: eng_stop en 'actual' == motor original; largos: stop estrecho frente a subir el riesgo hasta la misma caida DEV."""
from comun import *
from motor import met
import paso4_lib as L
for tf in TFS:
    for s in "LS":
        e, t = L.run(tf, s, fbL=0.0); R = P.run(tf, enL=s == "L", enS=s == "S")
        o = pd.Series(R["eq"], index=R["idx"]); o = o[o.index >= T("2017-08-17")]
        assert np.allclose(e.values, o.values) and len(t) == len(R["tr"]), (tf, s)
print("control motor de stop = original: OK (6/6)")
def go(tf, k=5.0, rm=1.0):
    A = P.arrays(tf); r0 = A["riskL"]; A["riskL"] = r0 * rm
    try: return L.run(tf, "L", kL=k)
    finally: A["riskL"] = r0
rows = []
for tf in TFS:
    for f in (0.5, 0.67, 0.83):
        e, t = go(tf, 5 * f); dd = met(e, t, "DEV")["dd"]; lo, hi = 0.5, 6.0
        for _ in range(30):
            mid = (lo + hi) / 2
            if met(*go(tf, 5.0, mid), "DEV")["dd"] < dd: hi = mid
            else: lo = mid
        e2, t2 = go(tf, 5.0, lo)
        for nom, (ee, tt) in ((f"stop x{f}", (e, t)), (f"stop actual, riesgo x{lo:.2f}", (e2, t2))):
            rows.append(dict(tf=tf, variante=nom, **{f"{s}_{k}": round(met(ee, tt, s)[k], 1) for s in ("DEV", "OOS1", "N2026") for k in ("ret", "dd")}))
X = pd.DataFrame(rows); X.to_csv("paso6_largos_misma_caida.csv", index=False); pd.set_option("display.width", 250); print(X.to_string(index=False))
