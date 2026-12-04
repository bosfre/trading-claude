"""Fase 1: dónde falla VW1 (descriptivo). Escribe diag_*.csv."""
import numpy as np, pandas as pd, comun as C
P = C.P
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 40); pd.set_option("display.max_rows", 300)
TFH = {"1h": 1, "4h": 4, "1d": 24}
years = []; dds = []; trades = []
for tf in C.TFS:
    R = C.run_vw1(tf); A = P.arrays(tf); idx = R["idx"]; e = pd.Series(R["eq"], idx); tr = R["tr"]
    c = pd.Series(A["c"], idx)
    # --- años ---
    T = pd.DataFrame(tr[:, :10], columns=["ei", "xi", "lado", "pe", "ps", "ret", "pnl", "mot", "eqb", "sz"])
    T["ano"] = idx[T.xi.astype(int)].year
    for y, g in T.groupby("ano"):
        ye = e[e.index.year == y]; prev = e[e.index.year < y]
        base = prev.iloc[-1] if len(prev) else 1.0
        x = ye / base; dd = (x / np.maximum.accumulate(np.r_[1, x.values])[1:] - 1).min()
        eth = c[c.index.year == y]; ethr = eth.iloc[-1] / (c[c.index.year < y].iloc[-1] if len(c[c.index.year < y]) else eth.iloc[0]) - 1
        years.append(dict(tf=tf, ano=y, ret=x.iloc[-1] - 1, dd=dd, eth=ethr,
                          log_long=np.log1p(g[g.lado == 1].ret).sum(), log_short=np.log1p(g[g.lado == -1].ret).sum(),
                          nL=(g.lado == 1).sum(), nS=(g.lado == -1).sum(), winL=(g[g.lado == 1].ret > 0).mean(), winS=(g[g.lado == -1].ret > 0).mean()))
    # --- episodios de caída ---
    x = e.values; pk = np.maximum.accumulate(x); dd = x / pk - 1
    ep = []; i = 0; n = len(x)
    while i < n:
        if dd[i] < 0:
            j = i
            while j < n and dd[j] < 0: j += 1
            k = i + int(np.argmin(dd[i:j])); ep.append((dd[k], i - 1, k, j)); i = j
        else: i += 1
    for d0, a, b, r in sorted(ep)[:4]:
        g = T[(T.xi >= a) & (T.xi <= b)]
        dds.append(dict(tf=tf, caida=d0, pico=idx[a], suelo=idx[b], recupera=(idx[r] if r < n else None), dias_hasta_suelo=(idx[b] - idx[a]).days,
                        log_long=np.log1p(g[g.lado == 1].ret).sum(), log_short=np.log1p(g[g.lado == -1].ret).sum(), nL=(g.lado == 1).sum(), nS=(g.lado == -1).sum(),
                        eth_en_caida=A["c"][b] / A["c"][a] - 1))
    # --- operaciones con contexto ---
    span = 800 / TFH[tf]; ema = c.ewm(span=span, adjust=False).mean().values
    fL, *_ = __import__("pruebas_aleatorias_filters").filt(tf) if False else (None,)
    hi = A["h"]; lo = A["l"]
    for t in tr:
        ei, xi, lado = int(t[0]), int(t[1]), int(t[2])
        seg = next(s for s in ("TRAIN", "VAL", "OOS", "NUEVO") if C.seg_bounds(idx, s)[0] <= xi < C.seg_bounds(idx, s)[1])
        j = ei - 1
        atr = A["atrL"][j] if lado == 1 else A["atrS"][j]
        mfe = (hi[ei:xi + 1].max() / t[3] - 1) if lado == 1 else (1 - lo[ei:xi + 1].min() / t[3])
        k60 = max(0, j - int(60 * 24 / TFH[tf]))
        mom60 = A["c"][j] / A["c"][k60] - 1
        atrp = atr / A["c"][j]
        ext = (A["c"][j] - ema[j]) / A["atrL"][j]                          # distancia a la EMA 800 h en ATR del LONG
        # barras desde que el cierre cruzó por encima (LONG) / debajo (SHORT) de la EMA 800 h
        above = (A["c"][:j + 1] > ema[:j + 1]) if lado == 1 else (A["c"][:j + 1] < ema[:j + 1])
        nz = np.flatnonzero(~above); since = (j - nz[-1]) if len(nz) else j
        trades.append(dict(tf=tf, tramo=seg, lado=lado, entrada=idx[ei], ret=t[5], mot=int(t[7]), mfe=mfe, barras=xi - ei,
                           mom60=mom60, atrp=atrp, ext_atr=ext, horas_desde_cruce=since * TFH[tf]))
Y = pd.DataFrame(years); D = pd.DataFrame(dds); Tr = pd.DataFrame(trades)
Y.to_csv("diag_anual.csv", index=False); D.to_csv("diag_caidas.csv", index=False); Tr.to_csv("diag_operaciones.csv", index=False)
print("== AÑOS"); print(Y.round(3).to_string(index=False))
print("== CAÍDAS"); print(D.round(3).to_string(index=False))
