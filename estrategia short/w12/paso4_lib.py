from comun import *
import eng_stop
from motor import met
def run(tf, side, kL=5.0, fixL=0.0, fS=1.0, fixS=0.0, fbL=1.0, cm=1.0):
    A = P.arrays(tf); q = A["tpS"]; fee = 0.0008 * cm
    PL = np.array([kL, 5.0, A["riskL"], 2.0, 20.0, fee, 0.0, 0.0, 0.0, fixL])
    PS = np.array([A["mS"], A["riskS"], 2.0, (q[0] / 100 if q else 0.0), (q[1] if q else 0.0), fee, 0.0, 0.0, fixS, fS])
    F = np.array([float(side == "L"), float(side == "S"), 1.0, fbL, 0.0])
    eq, pos, tr, _ = eng_stop.joint(A["o"], A["h"], A["l"], A["c"], A["atrL"], A["leL"], A["warmL"], A["atrS"], A["sS"], PL, PS, F)
    idx = A["idx"]; e = pd.Series(eq, index=idx); e = e[e.index >= T("2017-08-17")]
    t = pd.DataFrame(dict(tx=idx[tr[:, 1].astype(int)], ret=tr[:, 5]))
    return e, t
