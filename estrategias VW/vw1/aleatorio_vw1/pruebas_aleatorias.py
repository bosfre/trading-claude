"""VW1 contra entradas y salidas aleatorias (ver prereg_aleatorio.txt, escrito antes de ejecutar).
Uso:  python pruebas_aleatorias.py [n_sim]      (por defecto 1000)
Escribe en esta carpeta: resumen_aleatorio.csv, simulaciones_aleatorio.csv.gz, calibracion_aleatorio.csv, real_VW1_costes_tv.csv."""
import os, sys, time, zlib
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "backtest_vw1")); sys.path.insert(0, HERE)
import prep_vw as P, eng_vw, eng_rand as ER, exp10      # noqa: E402

NSIM = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
FEE, SLIP = 0.0006, 0.0006                              # costes del TradingView del usuario, iguales para todo
SEGS = {"TRAIN": ("2017-08-17", "2022-01-01"), "VAL": ("2022-01-01", "2024-01-01"), "OOS": ("2024-01-01", None), "FULL": ("2017-08-17", None)}
TESTS = {  # nombre: (entrada LONG, entrada SHORT, salida LONG al azar, salida SHORT al azar)   entrada: real | azar | filtro
    "1a": ("azar", "real", 0, 0), "1b": ("real", "azar", 0, 0), "1c": ("azar", "azar", 0, 0),
    "2a": ("real", "real", 1, 0), "2b": ("real", "real", 0, 1), "2c": ("real", "real", 1, 1),
    "3": ("azar", "azar", 1, 1),
    "4a": ("filtro", "real", 0, 0), "4b": ("real", "filtro", 0, 0), "4c": ("filtro", "filtro", 0, 0)}
DESC = {"1a": "Entrada LONG al azar", "1b": "Entrada SHORT al azar", "1c": "Entradas al azar (los dos lados)",
        "2a": "Salida LONG al azar", "2b": "Salida SHORT al azar", "2c": "Salidas al azar (los dos lados)",
        "3": "Todo al azar", "4a": "Entrada LONG al azar dentro del filtro", "4b": "Entrada SHORT al azar dentro del filtro",
        "4c": "Entradas al azar dentro del filtro (los dos lados)"}


def filters(tf):
    """Filtro de tendencia de cada lado sin el gatillo (para las pruebas 4)."""
    S = P.series(); s = S[("ETH", tf)]
    v = dict(exp10.V9); v["p"] = dict(exp10.V9["p"], ent="lvl")       # 'lvl': le = (cierre > EMA 800 h) & BTC > EMA 800 h, sin la ruptura
    dL, _, _ = exp10.gen10(s, v)
    W = P.W; T = W.TF(s.df, tf); cfg = W.W10[tf]                      # mismo cálculo que W.build_signal, sin ruptura ni pullback
    c, atr = T.c, T.atr; nt = W.RD(cfg["trend"] * T.f); ema = T.ema(cfg["trend"])
    fS = (c < ema) & ~np.isnan(atr)
    Wv, q = cfg["vol"]; fS = fS & ~((T.atr / T.c) > T.volthr(Wv, q))
    if cfg.get("ext"): fS = fS & (((ema - c) / atr) <= cfg["ext"])
    fS[:nt] = False
    return np.asarray(dL["le"], bool), fS, nt


class Ctx:
    def __init__(self, tf):
        A = P.arrays(tf); self.A = A; self.tf = tf; self.n = len(A["c"]); self.idx = A["idx"]
        tpS = A["tpS"]
        self.PL = np.array([5.0, 5.0, A["riskL"], 2.0, 20.0, FEE, SLIP, 0.0, 0.0])
        self.PS = np.array([A["mS"], A["riskS"], 2.0, (tpS[0] / 100 if tpS else 0.0), (tpS[1] if tpS else 0.0), FEE, SLIP, 0.0])
        self.fL, self.fS, self.ntS = filters(tf)
        self.okL = np.zeros(self.n, bool); self.okL[A["warmL"]:] = True     # barras donde puede haber señal al azar
        self.okS = np.zeros(self.n, bool); self.okS[self.ntS:] = True
        self.seg = {}
        for k, (a, b) in SEGS.items():
            i0 = int(self.idx.searchsorted(pd.Timestamp(a))); i1 = self.n if b is None else int(self.idx.searchsorted(pd.Timestamp(b)))
            self.seg[k] = (i0, i1, (self.idx[i1 - 1] - self.idx[i0]).total_seconds() / 86400 / 365.25)
        self.one = np.ones(1, np.int64)

    def run(self, sL, sS, rxL=0, rxS=0, durL=None, durS=None):
        A = self.A
        F = np.array([1.0, 1.0, 1.0, 0.0, 0.0, float(rxL), float(rxS)])
        return ER.joint(A["o"], A["h"], A["l"], A["c"], A["atrL"], sL, A["warmL"], A["atrS"], sS, self.PL, self.PS, F,
                        self.one if durL is None else durL, self.one if durS is None else durS)

    def metrics(self, eq, tr):
        out = {}
        for k, (i0, i1, yrs) in self.seg.items():
            base = eq[i0 - 1] if i0 > 0 else 1.0
            x = eq[i0:i1] / base
            mdd = float((x / np.maximum.accumulate(np.r_[1.0, x])[1:] - 1).min()); ret = float(x[-1] - 1)
            cagr = (1 + ret) ** (1 / yrs) - 1 if ret > -1 else -1.0
            t = tr[(tr[:, 1] >= i0) & (tr[:, 1] < i1)]; pnl = t[:, 6]
            gl = -pnl[pnl <= 0].sum()
            pf = pnl[pnl > 0].sum() / gl if gl > 0 else np.nan
            out[k] = dict(cagr=cagr, mdd=mdd, calmar=(cagr / -mdd if mdd < 0 else np.nan), pf=pf,
                          nL=int((t[:, 2] == 1).sum()), nS=int((t[:, 2] == -1).sum()))
        return out


def rand_sig(rng, n, p, ok):
    return (rng.random(n) < p) & ok


def calibrate(C, test, nL_t, nS_t, durL, durS, reps=40):
    """Probabilidad por barra de cada lado al azar para que el nº medio de operaciones (todo el periodo) iguale al real."""
    eL, eS, rxL, rxS = TESTS[test]
    okL = C.okL & (C.fL if eL == "filtro" else True); okS = C.okS & (C.fS if eS == "filtro" else True)
    p = {"L": nL_t / okL.sum() * 3, "S": nS_t / okS.sum() * 3}
    sides = [x for x, e in (("L", eL), ("S", eS)) if e != "real"]

    def mean_n(pL, pS):
        nl = ns = 0
        for r in range(reps):
            rng = np.random.default_rng(10_000_000 + r)
            sL = rand_sig(rng, C.n, pL, okL) if eL != "real" else C.A["leL"]
            sS = rand_sig(rng, C.n, pS, okS) if eS != "real" else C.A["sS"]
            dL = rng.choice(durL, 4000) if rxL else None; dS = rng.choice(durS, 4000) if rxS else None
            _, _, tr, _ = C.run(sL, sS, rxL, rxS, dL, dS)
            nl += (tr[:, 2] == 1).sum(); ns += (tr[:, 2] == -1).sum()
        return nl / reps, ns / reps

    for _ in range(3 if len(sides) == 2 else 1):
        for sd in sides:
            lo, hi = np.log(p[sd]) - 6, np.log(min(0.999, p[sd] * 50))
            tgt = nL_t if sd == "L" else nS_t
            for _ in range(16):
                mid = (lo + hi) / 2; q = dict(p); q[sd] = np.exp(mid)
                got = mean_n(q["L"], q["S"])[0 if sd == "L" else 1]
                if got < tgt: lo = mid
                else: hi = mid
            p[sd] = np.exp((lo + hi) / 2)
    return p, mean_n(p["L"], p["S"])


def main():
    t0 = time.time(); summ = []; sims = []; cal = []; reals = []
    for tf in P.TFS:
        C = Ctx(tf); A = C.A
        # --- comprobación: con salida real, eng_rand == eng_vw (el motor validado de VW1) ---
        F5 = np.array([1.0, 1.0, 1.0, 0.0, 0.0])
        e0, _, t0r, _ = eng_vw.joint(A["o"], A["h"], A["l"], A["c"], A["atrL"], A["leL"], A["warmL"], A["atrS"], A["sS"], C.PL, C.PS, F5)
        eq, _, tr, _ = C.run(A["leL"], A["sS"])
        assert np.array_equal(eq, e0) and np.array_equal(tr, t0r), "eng_rand no reproduce eng_vw"
        R = C.metrics(eq, tr)
        for k, m in R.items(): reals.append(dict(tf=tf, tramo=k, **m))
        nL_t = int((tr[:, 2] == 1).sum()); nS_t = int((tr[:, 2] == -1).sum())
        durL = np.maximum(1, (tr[tr[:, 2] == 1, 1] - tr[tr[:, 2] == 1, 0]).astype(np.int64))
        durS = np.maximum(1, (tr[tr[:, 2] == -1, 1] - tr[tr[:, 2] == -1, 0]).astype(np.int64))
        print(f"[{tf}] real: OOS Calmar {R['OOS']['calmar']:.2f}  FULL Calmar {R['FULL']['calmar']:.2f}  LONG {nL_t}  SHORT {nS_t}", flush=True)
        for ti, (test, (eL, eS, rxL, rxS)) in enumerate(TESTS.items()):
            if eL == "real" and eS == "real":
                p = {"L": np.nan, "S": np.nan}; chk = (np.nan, np.nan)
            else:
                p, chk = calibrate(C, test, nL_t, nS_t, durL, durS)
            okL = C.okL & (C.fL if eL == "filtro" else True); okS = C.okS & (C.fS if eS == "filtro" else True)
            cal.append(dict(tf=tf, prueba=test, p_long=p["L"], p_short=p["S"], n_long_obj=nL_t, n_short_obj=nS_t, n_long_medio_calib=chk[0], n_short_medio_calib=chk[1]))
            rows = []
            for k in range(NSIM):
                rng = np.random.default_rng(zlib.crc32(f'{tf}-{test}'.encode()) % 1_000_003 * 10_000 + k)
                sL = rand_sig(rng, C.n, p["L"], okL) if eL != "real" else A["leL"]
                sS = rand_sig(rng, C.n, p["S"], okS) if eS != "real" else A["sS"]
                dL = rng.choice(durL, 4000) if rxL else None; dS = rng.choice(durS, 4000) if rxS else None
                e, pos, t, _ = C.run(sL, sS, rxL, rxS, dL, dS)
                M = C.metrics(e, t); ex = float((pos != 0).mean())
                for seg, m in M.items(): rows.append(dict(tf=tf, prueba=test, sim=k, tramo=seg, expo=ex, **m))
            D = pd.DataFrame(rows); sims.append(D)
            for seg in SEGS:
                d = D[D.tramo == seg]; r = R[seg]
                row = dict(tf=tf, prueba=test, descripcion=DESC[test], tramo=seg)
                for met in ("calmar", "cagr", "mdd", "pf"):
                    v = d[met].dropna().values; rv = r[met]
                    row[f"{met}_real"] = rv; row[f"{met}_azar_p50"] = float(np.median(v)) if len(v) else np.nan
                    row[f"{met}_azar_p95"] = float(np.percentile(v, 95)) if len(v) else np.nan
                    row[f"{met}_percentil_real"] = float((v < rv).mean() * 100 + (v == rv).mean() * 50) if len(v) else np.nan
                row.update(nL_real=r["nL"], nS_real=r["nS"], nL_azar_medio=float(d.nL.mean()), nS_azar_medio=float(d.nS.mean()),
                           expo_azar_media=float(d.expo.mean()))
                summ.append(row)
            o = [x for x in summ if x["tf"] == tf and x["prueba"] == test and x["tramo"] == "OOS"][0]
            print(f"  {test:3s} {DESC[test]:50s} OOS Calmar real {o['calmar_real']:.2f}  azar p50 {o['calmar_azar_p50']:.2f}  "
                  f"p95 {o['calmar_azar_p95']:.2f}  percentil {o['calmar_percentil_real']:.1f}   ({time.time() - t0:.0f}s)", flush=True)
    pd.DataFrame(summ).to_csv(os.path.join(HERE, "resumen_aleatorio.csv"), index=False)
    pd.concat(sims).to_csv(os.path.join(HERE, "simulaciones_aleatorio.csv.gz"), index=False, float_format="%.6g")
    pd.DataFrame(cal).to_csv(os.path.join(HERE, "calibracion_aleatorio.csv"), index=False)
    pd.DataFrame(reals).to_csv(os.path.join(HERE, "real_VW1_costes_tv.csv"), index=False)
    print("listo", f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
