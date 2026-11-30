from lib import *
for tf in TFS:
    A,grp,last=PR[tf]
    # coherencia velas TF vs 1H
    d=pd.DataFrame(dict(g=grp,o=H["o"],h=H["h"],l=H["l"],c=H["c"])).groupby("g").agg(o=("o","first"),h=("h","max"),l=("l","min"),c=("c","last"))
    bad={k:int((np.abs(d[k].values/A[k][d.index]-1)>0.002).sum()) for k in "ohlc"}
    R=sim(tf); O=P.run(tf,True,True,"pine",1.0); m=P.stats(O); s=met(R,tfclose=True); s2=met(R)
    print(tf,"velas TF sin 1H:",len(A["c"])-len(d),"| difieren >0,2%:",bad)
    print(f"   original ret {m['ret']*100:.0f}% cagr {m['cagr']*100:.1f} dd {m['mdd']*100:.1f} n {m['n']}  | rejilla 1H: ret {s['ret']:.0f}% cagr {s['cagr']:.1f} dd {s['dd']:.1f} n {s['n']} | dd medido cada hora {s2['dd']:.1f}")
