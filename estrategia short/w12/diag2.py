from motor import *
for tf in TFS:
    eq, tr, s = run(tf, "W10"); Tf = tfobj(tf); H = HRS[tf]; idx = Tf.idx
    b = df("BTC", tf).close; nb = max(20, round(800 / H)); tr["btc_alcista"] = (b > b.ewm(span=nb, adjust=False).mean()).reindex(idx).fillna(False).values[tr.j.values]
    d1 = df("ETH", "1d").close; f = d1 > d1.rolling(200, min_periods=50).mean(); f.index = f.index + pd.Timedelta("1D")
    tr["sobre_sma200"] = f.reindex(idx + pd.Timedelta(hours=H), method="ffill").fillna(False).values[tr.j.values]
    for nom, t in (("hasta 2026-01", tr[tr.tx < T("2026-01-11")]), ("2026", tr[tr.tx >= T("2026-01-11")])):
        print(f"\n== {tf} W10 {nom}: {len(t)} ops")
        for col in ("tipo", "btc_alcista", "sobre_sma200"):
            g = t.groupby(col).ret.agg(n="size", acierto=lambda r: (r > 0).mean() * 100, media=lambda r: r.mean() * 100,
                                       PF=lambda r: r[r > 0].sum() / -r[r <= 0].sum(), crece=lambda r: np.prod(1 + r))
            print(g.round(2).to_string())
        l = t[t.ret <= 0]; w = t[t.ret > 0]
        print(f"perdedoras {len(l)}: nunca +0,5R {np.mean(l.mfe_R<0.5)*100:.0f}% | llegaron a +1R {np.mean(l.mfe_R>=1)*100:.0f}% | duracion med {l.bars.median()*H:.0f} h (ganadoras {w.bars.median()*H:.0f} h)")
        cap = (w.ret / (w.frac * (w.mfe_R * w.dist))).median()
        print(f"ganadoras capturan (mediana) {cap*100:.0f}% del mejor recorrido | 5 mejores = {t.ret.nlargest(5).sum()/t.ret.sum()*100 if t.ret.sum()>0 else float('nan'):.0f}% de la suma neta")
    y = (eq.resample("YE").last() / eq.resample("YE").last().shift(1).fillna(1) - 1) * 100
    e = df("ETH", "1d").close.resample("YE").last(); ey = (e / e.shift(1) - 1) * 100
    print(pd.DataFrame({"cortos": y.values, "ETH": ey.reindex(y.index).values}, index=y.index.year).round(0).to_string())
