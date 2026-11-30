"""Take profit fijo en VW1 con el motor y las senales originales. Datos originales (hasta 2026-10-03) + Twelve Data 1h hasta 2026-11-30.
Criterio fijado antes de ejecutar: un TP fijo sustituye al actual solo si el mismo valor mejora el Calmar en TRAIN y en VAL a la vez en >=2 de 3 TF.
Ejecutar: pip install numba pandas numpy scipy && python run_tp.py"""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "backtest_vw1")); sys.path.insert(0, HERE)
import prep_vw as P, data8, eng_vw, eng_vw_tp
_td = data8.td_1h
def td_ext(a):
    d = _td(a)
    f = os.path.join(HERE, "datos", f"td_{a.lower()}_1h_oct_nov.csv")
    if os.path.exists(f):
        n = pd.read_csv(f, parse_dates=["datetime"]).rename(columns={"datetime": "timestamp"}).set_index("timestamp"); n["volume"] = 0.0
        d = pd.concat([d, n[n.index > d.index.max()][d.columns]])
    return d
TFS = P.TFS
P.CUTS["OOS"] = ("2024-01-01", None); P.CUTS["NUEVO"] = ("2026-10-04", None)
SEGS = ("TRAIN", "VAL", "OOS", "FULL", "NUEVO")

def run(tf, tpL=(0, 0.0), tpS=(0, 0.0), model="pine"):
    A = P.arrays(tf); (fL, sL, sxL, fuL), (fS, slS, fuS) = eng_vw.costs(model, tf)
    q = A["tpS"]
    PL = np.array([5.0, 5.0, A["riskL"], 2.0, 20.0, fL, sL, sxL, fuL, tpL[0], tpL[1]])
    PS = np.array([A["mS"], A["riskS"], 2.0, (q[0] / 100 if q else 0.0), (q[1] if q else 0.0), fS, slS, fuS, tpS[0], tpS[1]])
    F = np.array([1.0, 1.0, 1.0, float(model == "orig"), 0.0])
    eq, pos, tr, cnt = eng_vw_tp.joint(A["o"], A["h"], A["l"], A["c"], A["atrL"], A["leL"], A["warmL"], A["atrS"], A["sS"], PL, PS, F)
    return dict(eq=eq, pos=pos, tr=tr, cnt=cnt, idx=A["idx"], n=len(eq))

V = [(f"{x} %", (1, x / 100)) for x in (3, 5, 8, 10, 15, 20, 25, 30, 40, 50)] + [(f"{k:g}R", (2, float(k))) for k in (1, 1.5, 2, 3, 4, 6, 8)] + [("sin TP", (3, 0.0))]

def check():
    """Con modo 0 el motor modificado debe reproducir el original barra a barra (datos originales)."""
    for tf in TFS:
        for m in ("pine", "orig"):
            a = P.run(tf, model=m); b = run(tf, model=m)
            assert np.allclose(a["eq"], b["eq"], rtol=0, atol=1e-9) and len(a["tr"]) == len(b["tr"]), (tf, m)
            s = P.stats(a, "FULL"); print(f"{tf} {m}: original {s['ret']*100:,.0f} % / {s['mdd']*100:.1f} % ({s['n']} ops) = motor TP en modo actual")

if __name__ == "__main__":
    check()
    data8.td_1h = td_ext; P._S = None; P._CACHE.clear()
    rows = []; stops = []
    for tf in TFS:
        print(tf, "datos hasta", P.arrays(tf)["idx"][-1])
        for model in ("pine", "orig"):
            combos = [("VW1 actual", "-", (0, 0.0), (0, 0.0))]
            for n, v in V:
                combos += [(n, "ambos", v, v), (n, "solo largos", v, (0, 0.0)), (n, "solo cortos", (0, 0.0), v)]
            for n, side, a, b in combos:
                R = run(tf, a, b, model)
                for seg in SEGS:
                    m = P.stats(R, seg)
                    if m: rows.append(dict(tf=tf, costes=model, variante=n, lado=side, tramo=seg, **m))
        R = run(tf); A = P.arrays(tf)
        for lado in (1, -1):
            t = R["tr"][(R["tr"][:, 2] == lado) & (R["tr"][:, 7] != 2)]
            reach = np.array([(A["h"][int(r[0]):int(r[1]) + 1].max() / r[3] - 1) if lado == 1 else (1 - A["l"][int(r[0]):int(r[1]) + 1].min() / r[3]) for r in t])
            i = t[:, 0].astype(int)
            dist = 5 * A["atrL"][i - 1] / t[:, 3] if lado == 1 else np.abs(A["c"][i - 1] + A["mS"] * A["atrS"][i - 1] - t[:, 3]) / t[:, 3]
            lose = t[:, 5] < 0
            stops.append(dict(tf=tf, lado="largo" if lado == 1 else "corto", ops=len(t), stop_inicial_med=np.median(dist),
                              sale_mejor_que_entrada=np.mean(lado * (t[:, 4] - t[:, 3]) > 0), perdida_med=np.median(t[lose, 5]), perdida_peor=t[:, 5].min(),
                              llego_5_y_perdio=np.mean(lose[reach >= 0.05])))
    X = pd.DataFrame(rows); X.to_csv(os.path.join(HERE, "resultados_TP_fijo.csv"), index=False)
    S = pd.DataFrame(stops); S.to_csv(os.path.join(HERE, "stops_VW1.csv"), index=False); print(S.round(3).to_string(index=False))
    for model in ("pine", "orig"):
        r = X[X.costes == model]; base = r[r.variante == "VW1 actual"].set_index(["tf", "tramo"]).calmar; out = []
        for (v, s), g in r[r.variante != "VW1 actual"].groupby(["variante", "lado"], sort=False):
            g = g.set_index(["tf", "tramo"]); better = lambda t, w: g.calmar[(t, w)] > base[(t, w)]
            out.append(dict(variante=v, lado=s, TF_train_y_val=sum(better(t, "TRAIN") and better(t, "VAL") for t in TFS),
                            TF_oos=sum(better(t, "OOS") for t in TFS), TF_full=sum(better(t, "FULL") for t in TFS)))
        k = pd.DataFrame(out); k.to_csv(os.path.join(HERE, f"criterio_{model}.csv"), index=False)
        print("\n", model, "pasan:\n", k[k.TF_train_y_val >= 2].to_string(index=False))
    for model in ("pine", "orig"):
        for w in ("OOS", "FULL"):
            r = X[(X.costes == model) & (X.tramo == w) & ((X.variante == "VW1 actual") | ((X.lado == "ambos") & X.variante.isin(["3 %", "5 %", "10 %", "20 %"])) | ((X.lado == "solo largos") & (X.variante == "4R")))]
            p = r.assign(k=r.variante + " " + r.lado, ret=r.ret * 100, mdd=r.mdd * 100, win=r.win * 100).pivot_table(index="k", columns="tf", values=["ret", "mdd", "win"], sort=False)
            print("\n", model, w); print(p.round(0).to_string())
    print(X[(X.variante == "VW1 actual") & (X.costes == "pine")][["tf", "tramo", "ret", "mdd", "n", "win"]].round(3).to_string(index=False))
