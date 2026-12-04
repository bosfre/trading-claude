"""Base común del estudio de mejora de VW1: datos (originales + Twelve Data 1h hasta 2026-11-30, como stops_tp), costes TradingView
(0,06 % + 0,06 % por lado), tramos y métricas. Motor: el de VW1 (backtest_vw1/eng_vw.joint) o el modificado (eng_mej.py)."""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__))
VW1 = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(VW1, "backtest_vw1")); sys.path.insert(0, HERE)
import prep_vw as P, data8, eng_vw                                    # noqa: E402

_td = data8.td_1h
def _td_ext(a):
    d = _td(a)
    f = os.path.join(VW1, "stops_tp", "datos", f"td_{a.lower()}_1h_oct_nov.csv")
    if not os.path.exists(f): return d
    n = pd.read_csv(f, parse_dates=["datetime"]).rename(columns={"datetime": "timestamp"}).set_index("timestamp"); n["volume"] = 0.0
    return pd.concat([d, n[n.index > d.index.max()][d.columns]])
data8.td_1h = _td_ext; P._S = None; P._CACHE.clear()

TFS = P.TFS
FEE, SLIP = 0.0006, 0.0006
SEGS = {"TRAIN": ("2017-08-17", "2022-01-01"), "VAL": ("2022-01-01", "2024-01-01"), "OOS": ("2024-01-01", "2026-10-04"),
        "NUEVO": ("2026-10-04", None), "FULL": ("2017-08-17", None)}

def params(tf, cm=1.0):
    A = P.arrays(tf); tpS = A["tpS"]
    PL = np.array([5.0, 5.0, A["riskL"], 2.0, 20.0, FEE * cm, SLIP * cm, 0.0, 0.0])
    PS = np.array([A["mS"], A["riskS"], 2.0, (tpS[0] / 100 if tpS else 0.0), (tpS[1] if tpS else 0.0), FEE * cm, SLIP * cm, 0.0])
    return A, PL, PS

def run_vw1(tf, cm=1.0, enL=True, enS=True):
    A, PL, PS = params(tf, cm)
    F = np.array([float(enL), float(enS), 1.0, 0.0, 0.0])
    eq, pos, tr, cnt = eng_vw.joint(A["o"], A["h"], A["l"], A["c"], A["atrL"], A["leL"], A["warmL"], A["atrS"], A["sS"], PL, PS, F)
    return dict(eq=eq, pos=pos, tr=tr, idx=A["idx"])

def seg_bounds(idx, seg):
    a, b = SEGS[seg]
    i0 = int(idx.searchsorted(pd.Timestamp(a))); i1 = len(idx) if b is None else int(idx.searchsorted(pd.Timestamp(b)))
    return i0, i1

def met(R, seg):
    idx, e = R["idx"], R["eq"]; i0, i1 = seg_bounds(idx, seg)
    base = e[i0 - 1] if i0 > 0 else 1.0; x = e[i0:i1] / base
    mdd = float((x / np.maximum.accumulate(np.r_[1.0, x])[1:] - 1).min()); ret = float(x[-1] - 1)
    yrs = (idx[i1 - 1] - idx[i0]).total_seconds() / 86400 / 365.25
    cagr = (1 + ret) ** (1 / yrs) - 1 if (ret > -1 and yrs > 0.5) else np.nan
    t = R["tr"]; t = t[(t[:, 1] >= i0) & (t[:, 1] < i1)]; pnl = t[:, 6]; gl = -pnl[pnl <= 0].sum()
    return dict(ret=ret, cagr=cagr, mdd=mdd, calmar=(cagr / -mdd if (mdd < 0 and cagr == cagr) else np.nan),
                pf=(pnl[pnl > 0].sum() / gl if gl > 0 else np.nan), n=len(t), nL=int((t[:, 2] == 1).sum()), nS=int((t[:, 2] == -1).sum()))
