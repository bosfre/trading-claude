import os, sys, numpy as np, pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,os.path.join(HERE,"..","backtest_vw1")); sys.path.insert(0,HERE)
os.chdir(HERE)                                   # los CSV de salida se escriben junto a los scripts
import prep_vw as P, eng_stress as E
TFS=P.TFS
H=P.arrays("1h"); HI=H["idx"]
MAD=HI.tz_localize("UTC").tz_convert("Europe/Madrid").hour.values
ACT={"24h":np.ones(len(HI),bool), "08-24":(MAD>=8), "4 veces":np.isin(MAD,[8,14,19,23]), "1 vez":(MAD==9)}
def prep(tf):
    A=P.arrays(tf); ti=A["idx"]
    grp=np.searchsorted(ti.values,HI.values,side="right")-1; grp=np.clip(grp,0,None)
    last=np.r_[grp[1:]!=grp[:-1],True]
    return A,grp,last
PR={tf:prep(tf) for tf in TFS}
BASE=dict(feeL=.0008,slipL=0,sxL=0,fundL=0,feeS=.0008,slipS=0,sxS=0,fundS=0,fbL=0,delay=0,valid=0,pm=0,pf=0,act="24h",risk=1.0)
def sim(tf,seed=0,A=None,**kw):
    q=dict(BASE,**kw); A0,grp,last=PR[tf]; A=A0 if A is None else A
    tp=A["tpS"]
    Pm=np.array([A.get("kL",5),A["riskL"]*q["risk"],2,A.get("tpL",20),q["feeL"],q["slipL"],q["sxL"],q["fundL"]/8, A["mS"],A["riskS"]*q["risk"],2,(tp[0]/100 if tp else 0),(tp[1] if tp else 0),
                 q["feeS"],q["slipS"],q["sxS"],q["fundS"]/8, q["fbL"],q["delay"],q["valid"],q["pm"],q["pf"]],float)
    rng=np.random.default_rng(seed); m=len(A["c"])
    eq,tr,mi,ns=E.run(H["o"],H["h"],H["l"],H["c"],grp,last,ACT[q["act"]],A["c"],A["atrL"],A["leL"],A["warmL"],A["atrS"],A["sS"],Pm,rng.random(m),rng.random(m))
    return dict(eq=eq,tr=tr,missed=mi,nsig=ns,last=last)
def met(R,a="2017-08-17",b=None,tfclose=False):
    e=R["eq"]; i0=int(HI.searchsorted(pd.Timestamp(a))); i1=len(HI) if b is None else int(HI.searchsorted(pd.Timestamp(b)))
    base=e[i0-1] if i0 else 1.0; x=e[i0:i1]/base
    if tfclose: x=x[R["last"][i0:i1]]
    dd=(x/np.maximum.accumulate(np.r_[1,x])[1:]-1).min(); ret=x[-1]-1
    y=(HI[i1-1]-HI[i0]).total_seconds()/86400/365.25
    t=R["tr"]; t=t[(t[:,1]>=i0)&(t[:,1]<i1)]
    return dict(ret=ret*100,cagr=((1+ret)**(1/y)-1)*100,dd=dd*100,n=len(t))
