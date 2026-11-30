"""1) motor.backtest sin variantes == backtest_w11.backtest (mismos datos). 2) con los CSV hasta 2026-01-06 salen las cifras publicadas."""
from motor import *
for ver in ("W10", "W11"):
    for tf in TFS:
        Tf = tfobj(tf); cfg = dict((W.W10 if ver == "W10" else W.W11)[tf]); risk = (W.RISK10 if ver == "W10" else W.RISK11)[tf]
        eq, tr, s = run(tf, ver); _, marr = W.aux(Tf, cfg)
        i0 = int(Tf.idx.searchsorted(T("2017-08-17")))
        e2, t2 = W.backtest(Tf, s, i0, len(Tf.idx), m=cfg["m"], risk=risk, marr=marr, tp=cfg.get("tp"))
        dif = np.max(np.abs(eq.values / e2 - 1))
        D = P.series()[("ETH", tf)].df; D = D[D.index <= T({"1h": "2026-01-06 09:00", "4h": "2026-01-06 12:00", "1d": "2026-01-06"}[tf])]
        T2 = W.TF(D, tf); s2 = W.build_signal(T2, cfg); _, m2 = W.aux(T2, cfg)
        e3, t3 = W.backtest(T2, s2, int(D.index.searchsorted(T("2017-08-17"))), len(D), m=cfg["m"], risk=risk, marr=m2, tp=cfg.get("tp"))
        print(ver, tf, f"dif. entre motores {dif:.1e} ops {len(tr)}={len(t2)} | CSV hasta 01-06: {(e3[-1]-1)*100:.1f} % ({len(t3)} ops)")
