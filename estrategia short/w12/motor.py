"""Motor de cortos = backtest_w11.backtest + salidas nuevas (break-even, salida temporal, ruptura fallida). Sin variantes activas es identico."""
from comun import *
import bisect
HRS = {"1h": 1, "4h": 4, "1d": 24}
def backtest(Tf, sig, i0, i1, m, risk, marr=None, rw=None, tp=None, be=None, ts=None, fb=None, brk=None, level=None):
    o, h, l, c, atr = Tf.o, Tf.h, Tf.l, Tf.c, Tf.atr; FEE, SLIP = W.FEE, W.SLIP
    sidx = np.flatnonzero(sig).tolist(); n = i1 - i0; eqb = np.ones(n); eq = 1.0; tr = []; i = i0; last = i0; H = HRS[Tf.tf]
    while i < i1 - 1:
        p = bisect.bisect_left(sidx, i)
        if p >= len(sidx): break
        j = sidx[p]; e = j + 1
        if e >= i1: break
        eqb[last - i0:e - i0] = eq
        mm = m if marr is None else marr[j]
        er = o[e]; entry = er * (1 - SLIP); a0 = atr[j]; stp = c[j] + mm * a0; dist = mm * a0 / c[j]; stp0 = stp
        rk = risk if rw is None else risk * rw[j]
        notional = min(W.MAXLEV * eq, rk * eq / dist); qty = notional / entry; fee_in = FEE * notional; qrem = qty; real = 0.0
        tpl = None
        if tp is not None: tpl = c[j] - tp[1] * a0; tpq = qty * tp[0] / 100.0
        lo = er; k = e; part = False; leave = None
        while True:
            if leave: xr = o[k]; why = leave; break
            if o[k] >= stp: xr = o[k]; why = "gap"; break
            if h[k] >= stp: xr = stp; why = "stop"; break
            if tpl is not None and not part:
                px = o[k] if o[k] <= tpl else (tpl if l[k] <= tpl else None)
                if px is not None:
                    xp = px * (1 + SLIP); real += tpq * (entry - xp) - FEE * tpq * xp; qrem -= tpq; part = True
            if k == i1 - 1: xr = c[k]; why = "fin"; break
            if l[k] < lo: lo = l[k]
            ns = lo + mm * atr[k]
            if be is not None and lo <= entry - be * mm * a0: ns = min(ns, entry)
            if ns < stp: stp = ns
            held = (k - e + 1) * H
            if ts is not None and held >= ts and held - H < ts and c[k] >= entry: leave = "tiempo"
            if fb is not None and brk[j] and held <= fb and c[k] > level[j]: leave = "fallida"
            eqb[k - i0] = eq + real - fee_in + qrem * (entry - c[k]); k += 1
        xf = xr * (1 + SLIP); pnl = real + qrem * (entry - xf) - fee_in - FEE * qrem * xf; en = eq + pnl; eqb[k - i0] = en
        tr.append(dict(j=j, ei=e, xi=k, entry=er, exit=xr, ret=pnl / eq, why=why, bars=k - e + 1, dist=dist,
                       mfe_R=(er - lo) / (mm * a0), frac=notional / eq))
        eq = en; last = k + 1; i = k
    if last - i0 < n: eqb[last - i0:] = eq
    return pd.Series(eqb, index=Tf.idx[i0:i1]), pd.DataFrame(tr)

_TF = {}
def tfobj(tf, a="ETH"):
    if (a, tf) not in _TF: _TF[(a, tf)] = W.TF(df(a, tf), tf)
    return _TF[(a, tf)]

def run(tf, ver="W11", var=None, risk_mult=1.0, cost_mult=1.0, params=None, asset="ETH"):
    Tf = tfobj(tf, asset); cfg = dict((W.W10 if ver == "W10" else W.W11)[tf]); params = params or {}
    risk = (W.RISK10 if ver == "W10" else W.RISK11)[tf] * risk_mult
    s = W.build_signal(Tf, cfg); _, marr = W.aux(Tf, cfg); H = HRS[tf]; idx = Tf.idx; close = df(asset, tf).close
    kw = {}; rw = None
    nb = max(20, int(round(params.get("ema_h", 800) / H)))
    if var in ("F1", "F2", "F3"):
        b = df("BTC", tf).close
        if var in ("F1", "F2"):
            bull = (b > b.ewm(span=nb, adjust=False).mean()).reindex(idx).fillna(False).values.astype(bool)
            if var == "F1": s = s & ~bull
            else: rw = np.where(bull, params.get("w", 0.5), 1.0)
        else:
            r = (close / b.reindex(idx).ffill()); s = s & ~(r > r.ewm(span=nb, adjust=False).mean()).values
    if var == "F4":
        d1 = df("ETH", "1d").close; sma = d1.rolling(params.get("sma", 200), min_periods=50).mean()
        flag = (d1 > sma); flag.index = flag.index + pd.Timedelta("1D")
        up = flag.reindex(idx + pd.Timedelta(hours=H), method="ffill").fillna(False).values.astype(bool); s = s & ~up
    if var in ("X1", "X2"): kw["be"] = params.get("be", 1.0 if var == "X1" else 2.0)
    if var in ("X3", "X4"): kw["ts"] = params.get("ts", 72 if var == "X3" else 168)
    brk = (Tf.c < Tf.ema(cfg.get("trend", 600))) & (Tf.c < Tf.ll(cfg.get("look", 45)))
    if var == "X5": kw.update(fb=params.get("fb", 72), brk=brk, level=Tf.ll(cfg.get("look", 45)))
    i0 = int(idx.searchsorted(T("2017-08-17"))); i1 = len(idx)
    fee, slip = W.FEE, W.SLIP; W.FEE, W.SLIP = fee * cost_mult, slip * cost_mult
    try: eq, tr = backtest(Tf, s, i0, i1, cfg["m"], risk, marr=marr, rw=rw, tp=cfg.get("tp"), **kw)
    finally: W.FEE, W.SLIP = fee, slip
    if len(tr): tr["t"] = idx[tr.ei.values]; tr["tx"] = idx[tr.xi.values]; tr["tipo"] = np.where(brk[tr.j.values], "ruptura", "pullback")
    return eq, tr, s

def met(eq, tr, seg):
    a, b = SEG[seg]; m = (eq.index >= a) & (eq.index < b); s = eq[m]; prev = eq[eq.index < a]; base = prev.iloc[-1] if len(prev) else 1.0
    x = np.r_[1.0, s.values / base]; dd = (x / np.maximum.accumulate(x) - 1).min(); ret = x[-1] - 1
    yrs = (s.index[-1] - s.index[0]).total_seconds() / 86400 / 365.25; cagr = (1 + ret) ** (1 / yrs) - 1
    t = tr[(tr.tx >= a) & (tr.tx < b)]; g = t.ret[t.ret > 0].sum(); ls = -t.ret[t.ret <= 0].sum()
    return dict(ret=ret * 100, cagr=cagr * 100, dd=dd * 100, calmar=cagr / -dd if dd < 0 else np.nan, n=len(t),
                win=(t.ret > 0).mean() * 100 if len(t) else np.nan, pf=g / ls if ls else np.nan)
