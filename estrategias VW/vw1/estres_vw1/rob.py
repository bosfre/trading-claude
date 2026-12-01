from lib import *
import exp10, exp9, copy
W=P.W; S=P.series()
def arrays_p(tf,u):
    s=S[("ETH",tf)]
    v=copy.deepcopy(exp10.V9); v["p"].update(N_h=140*u[0],L_h=800*u[1],A_h=56*u[2]); v["p"]["xref"]["L_h"]=800*u[3]
    d,q,hi=exp10.gen10(s,v)
    cfg=dict(W.W10[tf]); cfg["trend"]=600*u[4]; cfg["look"]=45*u[5]; cfg["pb"]=cfg["pb"]*u[6]; cfg["vol"]=(750*u[7],min(.95,cfg["vol"][1]*u[8])); cfg["m"]=cfg["m"]*u[9]
    if cfg.get("ext"): cfg["ext"]=cfg["ext"]*u[10]
    T=W.TF(s.df,tf); sS=W.build_signal(T,cfg)
    A=dict(PR[tf][0]); A.update(atrL=np.asarray(d["atr"],float),leL=np.asarray(d["le"],bool),warmL=int(d["warm"]),atrS=np.asarray(T.atr,float),sS=np.asarray(sS,bool),mS=cfg["m"],kL=5*u[11],tpL=20*u[12])
    return A
# control: sin perturbar reproduce la base
for tf in TFS: print("control",tf, round(met(sim(tf,A=arrays_p(tf,np.ones(13))))["ret"]), round(met(sim(tf))["ret"]))
REAL=dict(feeL=.0005,slipL=.0005,sxL=.001,fundL=.0001,feeS=.0005,slipS=.0005,sxS=.001,fundS=.0001)
RM=dict(REAL,fbL=1,act="4 veces",valid=8)
print("\n== 1) parámetros +-20 % (300 combinaciones aleatorias, costes realistas, ejecución perfecta)")
rows=[]
for tf in TFS:
    rng=np.random.default_rng(1); out=[]
    for j in range(300):
        A=arrays_p(tf,rng.uniform(.8,1.2,13)); R=sim(tf,A=A,fbL=1,**REAL)
        out.append((met(R),met(R,"2024-01-01")))
    for k,per in enumerate(("2017-26","2024-26")):
        M=pd.DataFrame([x[k] for x in out]); b=met(sim(tf,fbL=1,**REAL),"2017-08-17" if k==0 else "2024-01-01")
        r=dict(tf=tf,periodo=per,base_cagr=b["cagr"],med_cagr=M.cagr.median(),p5_cagr=M.cagr.quantile(.05),base_dd=b["dd"],med_dd=M.dd.median(),p5_dd=M.dd.quantile(.05),pct_perdida=(M.ret<0).mean()*100,pct_peor_que_base=(M.cagr<b["cagr"]).mean()*100); rows.append(r)
T=pd.DataFrame(rows); T.to_csv("estres_parametros.csv",index=False); print(T.round(1).to_string(index=False))
print("\n== 2) quitando las mejores operaciones (costes realistas, 4 revisiones/día)")
rows=[]
for tf in TFS:
    R=sim(tf,**RM)
    for per,a in (("2017-26","2017-08-17"),("2024-26","2024-01-01")):
        i0=HI.searchsorted(pd.Timestamp(a)); t=R["tr"][R["tr"][:,1]>=i0]; r=t[:,3]; yrs=(HI[-1]-HI[i0]).days/365.25
        for q in (0,3,5,10):
            rr=np.sort(r)[:len(r)-q]; rows.append(dict(tf=tf,periodo=per,quitadas=q,ops=len(r),cagr=(np.prod(1+rr)**(1/yrs)-1)*100))
T=pd.DataFrame(rows); T.to_csv("estres_sin_mejores.csv",index=False); print(T.pivot_table(index=["periodo","tf","ops"],columns="quitadas",values="cagr").round(1).to_string())
print("\n== 3) rachas y peores tramos (costes realistas, 4 revisiones/día)")
rows=[]
for tf in TFS:
    for rk in (1.0,0.5):
        R=sim(tf,**dict(RM,risk=rk)); e=pd.Series(R["eq"],index=HI); d=e.resample("D").last().ffill()
        r=R["tr"][:,3]; st=mx=0
        for x in r:
            st=st+1 if x<=0 else 0; mx=max(mx,st)
        pk=d.cummax(); under=(d<pk); g=(~under).cumsum(); uw=under.groupby(g).sum().max()
        row=dict(tf=tf,riesgo=rk,dd=met(R)["dd"],racha_perdedoras=mx,dias_sin_maximo=int(uw))
        for days,nm in ((91,"3m"),(182,"6m"),(365,"12m")):
            rr=(d/d.shift(days)-1).dropna(); row["peor_"+nm]=rr.min()*100; row["neg_"+nm]=(rr<0).mean()*100
        row["expo_max"]=R["tr"][:,4].max(); row["expo_med"]=np.median(R["tr"][:,4]); row["expo_p90"]=np.quantile(R["tr"][:,4],.9); row["peor_op"]=r.min()*100
        for nm,a,b in (("mar2020","2020-03-01","2020-04-01"),("may2021","2021-05-01","2021-06-01"),("may_jun2022","2022-05-01","2022-07-01"),("nov2022","2022-11-01","2022-12-01")):
            m=met(R,a,b); row[nm]=m["ret"]
        rows.append(row)
T=pd.DataFrame(rows); T.to_csv("estres_rachas.csv",index=False); print(T.round(1).T.to_string())
print("\n== 4) próximos 12 meses: remuestreo de operaciones 2024-26 con ventaja recortada (4 revisiones, costes realistas, mitad de riesgo)")
rows=[]
for tf in TFS:
    for rk in (0.5,1.0):
        R=sim(tf,**dict(RM,risk=rk)); i0=HI.searchsorted(pd.Timestamp("2024-01-01")); r=R["tr"][R["tr"][:,1]>=i0,3]
        n=int(round(len(r)/((HI[-1]-HI[i0]).days/365.25)))
        for nm,keep in (("como 2024-26",1.0),("ventaja a la mitad",0.5),("sin ventaja",0.0)):
            # recorta la esperanza (en logaritmos) sin cambiar la dispersión
            lr=np.log1p(r); adj=lr-(1-keep)*lr.mean()
            rng=np.random.default_rng(3); p=np.exp(np.cumsum(rng.choice(adj,(20000,n)),axis=1)); pk=np.maximum.accumulate(np.c_[np.ones(20000),p],axis=1)[:,1:]; dd=(p/pk-1).min(axis=1)
            rows.append(dict(tf=tf,riesgo=rk,caso=nm,ops_año=n,ret_med=np.median(p[:,-1]-1)*100,ret_p5=np.quantile(p[:,-1]-1,.05)*100,p_perder=(p[:,-1]<1).mean()*100,dd_med=np.median(dd)*100,dd_p5=np.quantile(dd,.05)*100,p_dd20=(dd<-.2).mean()*100))
T=pd.DataFrame(rows); T.to_csv("estres_12meses.csv",index=False); print(T.round(1).to_string(index=False))
