from comun import *
print("== VW1 actual: largos frente a cortos (2017-08 -> 2026-11-30, 0,08 % por lado) ==")
for tf in TFS:
    R = P.run(tf); tr = R["tr"]; A = P.arrays(tf)
    for s, nm in ((1, "largos"), (-1, "cortos")):
        t = tr[tr[:, 2] == s]; r = t[:, 5]; w = r[r > 0]; l = r[r <= 0]
        i = t[:, 0].astype(int)
        dist = 5 * A["atrL"][i - 1] / t[:, 3] if s == 1 else (A["c"][i - 1] + A["mS"] * A["atrS"][i - 1] - t[:, 3]) / t[:, 3]
        move = s * (t[:, 4] / t[:, 3] - 1)
        # tocan el stop sin haber ido nunca a favor mas de 0,25 R
        fav = np.array([((A["h"][a:b + 1].max() / e - 1) if s == 1 else (1 - A["l"][a:b + 1].min() / e)) for a, b, e in zip(i, t[:, 1].astype(int), t[:, 3])])
        init = (r < 0) & (move <= -0.8 * dist)
        print(f"{tf} {nm}: n={len(t)} acierto {np.mean(r>0)*100:.0f}% | ganancia media {w.mean()*100:.2f}% perdida media {l.mean()*100:.2f}% peor {r.min()*100:.1f}% | "
              f"precio: perd {np.median(move[r<=0])*100:.1f}% | suma gan {w.sum()*100:.0f} suma perd {l.sum()*100:.0f} PF {w.sum()/-l.sum():.2f} | "
              f"crecimiento x{np.prod(1+r):.1f} | stop inicial med {np.median(dist)*100:.1f}% min {dist.min()*100:.1f} max {dist.max()*100:.1f} | perdidas con stop casi inicial {init.sum()}/{(r<=0).sum()}")
    ei = tr[:, 0].astype(int)
