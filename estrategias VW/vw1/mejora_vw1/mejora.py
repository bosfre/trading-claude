"""Fase 3: modificaciones M1-M3 de prereg_mejora.txt (carteras de temporalidades y de activos con VW1 sin cambios).
Escribe resultados_mejora.csv, criterio_mejora.csv y anual_mejora.csv."""
import numpy as np, pandas as pd
import comun as C
P = C.P; W = P.W; exp10 = P.exp10
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 400)
BAR = {"1h": pd.Timedelta(hours=1), "4h": pd.Timedelta(hours=4), "1d": pd.Timedelta(days=1)}
SEGS = ("TRAIN", "VAL", "OOS", "NUEVO", "FULL")
_cache = {}

def arrays(asset, tf):
    """Igual que prep_vw.arrays pero para cualquier activo (mismas señales, mismos parámetros)."""
    if asset == "ETH": return P.arrays(tf)
    if (asset, tf) in _cache: return _cache[(asset, tf)]
    s = P.series()[(asset, tf)]
    d, q, _ = exp10.gen10(s, exp10.V9)
    T = W.TF(s.df, tf); cfg = W.W10[tf]; sS = W.build_signal(T, cfg)
    A = dict(o=s.o, h=s.h, l=s.l, c=s.c, idx=s.idx, atrL=np.asarray(d["atr"], float), leL=np.asarray(d["le"], bool), warmL=int(d["warm"]),
             atrS=np.asarray(T.atr, float), sS=np.asarray(sS, bool), mS=float(cfg["m"]), tpS=cfg.get("tp"), riskS=P.RISK_S[tf], riskL=q["risk"])
    _cache[(asset, tf)] = A; return A

def run(asset, tf, cm=1.0):
    A = arrays(asset, tf); tpS = A["tpS"]
    PL = np.array([5.0, 5.0, A["riskL"], 2.0, 20.0, C.FEE * cm, C.SLIP * cm, 0.0, 0.0])
    PS = np.array([A["mS"], A["riskS"], 2.0, (tpS[0] / 100 if tpS else 0.0), (tpS[1] if tpS else 0.0), C.FEE * cm, C.SLIP * cm, 0.0])
    F = np.array([1.0, 1.0, 1.0, 0.0, 0.0])
    eq, pos, tr, _ = C.eng_vw.joint(A["o"], A["h"], A["l"], A["c"], A["atrL"], A["leL"], A["warmL"], A["atrS"], A["sS"], PL, PS, F)
    return dict(eq=eq, pos=pos, tr=tr, idx=A["idx"])

def hourly(R, tf, grid):
    """Equity al CIERRE de cada vela, llevada a la rejilla horaria (sin mirar el futuro)."""
    s = pd.Series(R["eq"], R["idx"] + BAR[tf]); s = s[~s.index.duplicated(keep="last")]
    return s.reindex(grid, method="ffill").fillna(1.0)

def seg_stats(e, seg):
    """e: equity horaria (Serie). Métricas del tramo con la cuenta normalizada al inicio del tramo."""
    a, b = C.SEGS[seg]
    x = e[(e.index > pd.Timestamp(a)) & ((e.index <= pd.Timestamp(b)) if b else True)]
    prev = e[e.index <= pd.Timestamp(a)]; base = prev.iloc[-1] if len(prev) else 1.0
    x = x / base; ret = x.iloc[-1] - 1; mdd = float((x / np.maximum.accumulate(np.r_[1.0, x.values])[1:] - 1).min())
    yrs = (x.index[-1] - x.index[0]).total_seconds() / 86400 / 365.25
    cagr = (1 + ret) ** (1 / yrs) - 1 if yrs > 0.5 and ret > -1 else np.nan
    return dict(ret=ret, cagr=cagr, mdd=mdd, calmar=(cagr / -mdd if mdd < 0 and cagr == cagr else np.nan))

def portfolio(curves, seg):
    """Cuentas separadas sin reequilibrar, capital repartido a partes iguales al inicio del tramo."""
    a, _ = C.SEGS[seg]; normed = []
    for e in curves:
        prev = e[e.index <= pd.Timestamp(a)]; base = prev.iloc[-1] if len(prev) else 1.0
        normed.append(e / base)
    return seg_stats(sum(normed) / len(normed), seg) if True else None

def main():
    grid = pd.date_range("2017-08-17 05:00", "2026-11-30 20:00", freq="h")
    rows = []; curves = {}
    for cm in (1.0, 2.0):
        for asset in ("ETH", "BTC", "DOGE"):
            for tf in C.TFS:
                R = run(asset, tf, cm); curves[(asset, tf, cm)] = hourly(R, tf, grid)
        for seg in SEGS:
            for asset in ("ETH", "BTC", "DOGE"):
                for tf in C.TFS:
                    if asset == "DOGE" and seg in ("TRAIN", "NUEVO", "FULL"): continue      # DOGE empieza en 2019-07 y acaba en 2026-10
                    rows.append(dict(costes=f"x{cm:g}", tramo=seg, cartera=f"{asset} {tf.upper()}", tipo="sola", **seg_stats(curves[(asset, tf, cm)], seg)))
            for tf in C.TFS:
                rows.append(dict(costes=f"x{cm:g}", tramo=seg, cartera=f"M2 ETH+BTC {tf.upper()}", tipo="M2", **portfolio([curves[("ETH", tf, cm)], curves[("BTC", tf, cm)]], seg)))
            rows.append(dict(costes=f"x{cm:g}", tramo=seg, cartera="M1 ETH 1H+4H+1D", tipo="M1", **portfolio([curves[("ETH", tf, cm)] for tf in C.TFS], seg)))
            rows.append(dict(costes=f"x{cm:g}", tramo=seg, cartera="M1b BTC 1H+4H+1D", tipo="M1b", **portfolio([curves[("BTC", tf, cm)] for tf in C.TFS], seg)))
            rows.append(dict(costes=f"x{cm:g}", tramo=seg, cartera="M3 ETH+BTC x 1H+4H+1D", tipo="M3", **portfolio([curves[(a, tf, cm)] for a in ("ETH", "BTC") for tf in C.TFS], seg)))
    D = pd.DataFrame(rows); D.to_csv(C.HERE + "/resultados_mejora.csv", index=False)
    # comprobación: ETH sola con la rejilla horaria ~ métricas del motor (diferencias solo por el ancla de la vela)
    # ---- correlaciones de retornos diarios (FULL, costes x1) ----
    dly = pd.DataFrame({f"{a} {tf.upper()}": curves[(a, tf, 1.0)].resample("D").last().pct_change() for a in ("ETH", "BTC") for tf in C.TFS}).dropna()
    dly.corr().round(2).to_csv(C.HERE + "/correlacion_diaria.csv")
    # ---- años ----
    yr = {}
    for nm, cs in [("ETH 1H", [("ETH", "1h")]), ("ETH 4H", [("ETH", "4h")]), ("ETH 1D", [("ETH", "1d")]), ("BTC 1H", [("BTC", "1h")]), ("BTC 4H", [("BTC", "4h")]),
                   ("BTC 1D", [("BTC", "1d")]), ("M1 ETH 3 TF", [("ETH", t) for t in C.TFS]), ("M3 ETH+BTC 3 TF", [(a, t) for a in ("ETH", "BTC") for t in C.TFS])]:
        out = {}
        for y in range(2018, 2027):
            parts = []
            for a, t in cs:
                e = curves[(a, t, 1.0)]; b = e[e.index <= pd.Timestamp(f"{y}-01-01")].iloc[-1]; parts.append(e[e.index.year == y] / b)
            x = sum(parts) / len(parts); out[y] = x.iloc[-1] - 1
        yr[nm] = out
    pd.DataFrame(yr).to_csv(C.HERE + "/anual_mejora.csv")
    # ---- criterio ----
    crit = []
    def g(cm, seg, nm, k="calmar"): return D[(D.costes == cm) & (D.tramo == seg) & (D.cartera == nm)][k].iloc[0]
    for cm in ("x1", "x2"):
        segs = ("TRAIN", "VAL", "OOS") if cm == "x1" else ("OOS",)
        ok1 = []
        for seg in segs:
            cal = [g(cm, seg, f"ETH {t.upper()}") for t in C.TFS]; dd = [g(cm, seg, f"ETH {t.upper()}", "mdd") for t in C.TFS]
            pc, pdd = g(cm, seg, "M1 ETH 1H+4H+1D"), g(cm, seg, "M1 ETH 1H+4H+1D", "mdd")
            ok = pc >= np.mean(cal) and abs(pdd) < np.mean(np.abs(dd)); ok1.append(ok)
            crit.append(dict(costes=cm, prueba="M1", tramo=seg, detalle=f"Calmar cartera {pc:.2f} vs media {np.mean(cal):.2f}; caída {pdd*100:.1f} % vs media {np.mean(dd)*100:.1f} %", cumple=ok))
        crit.append(dict(costes=cm, prueba="M1", tramo="TOTAL", detalle="", cumple=all(ok1)))
        okA = []; okB = []
        for t in C.TFS:
            T = t.upper()
            a = all(g(cm, s, f"BTC {T}", "ret") > 0 for s in segs); okA.append(a)
            o = g(cm, "OOS", f"M2 ETH+BTC {T}") > g(cm, "OOS", f"ETH {T}")
            tv = (g(cm, "TRAIN", f"M2 ETH+BTC {T}") > g(cm, "TRAIN", f"ETH {T}") or g(cm, "VAL", f"M2 ETH+BTC {T}") > g(cm, "VAL", f"ETH {T}")) if cm == "x1" else True
            okB.append(o and tv)
            crit.append(dict(costes=cm, prueba="M2", tramo=T, detalle=f"BTC sola rent>0 en {'/'.join(segs)}: {a}; cartera > ETH en OOS: {o}; en TRAIN o VAL: {tv}", cumple=(a if cm == 'x1' else True) and o and tv))
        crit.append(dict(costes=cm, prueba="M2", tramo="TOTAL", detalle=f"(a) {sum(okA)}/3 TF; (b) {sum(okB)}/3 TF", cumple=(sum(okA) >= 2 if cm == "x1" else True) and sum(okB) >= 2))
    K = pd.DataFrame(crit); K.to_csv(C.HERE + "/criterio_mejora.csv", index=False)
    x = D[D.costes == "x1"].pivot_table(index="cartera", columns="tramo", values=["cagr", "mdd", "calmar"], sort=False)
    print(x.reindex(columns=["TRAIN", "VAL", "OOS", "FULL"], level=1).round(3).to_string())
    print(D[(D.costes == "x1") & (D.tramo == "NUEVO")][["cartera", "ret", "mdd"]].round(3).to_string(index=False))
    print(D[(D.costes == "x2") & (D.tramo == "OOS")][["cartera", "cagr", "mdd", "calmar"]].round(3).to_string(index=False))
    print(K.to_string(index=False)); print(pd.read_csv(C.HERE + "/correlacion_diaria.csv", index_col=0)); print(pd.DataFrame(yr).round(3))

if __name__ == "__main__":
    main()
