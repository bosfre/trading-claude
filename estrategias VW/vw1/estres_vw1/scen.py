from lib import *
REAL=dict(feeL=.0005,slipL=.0005,sxL=.001,fundL=.0001,feeS=.0005,slipS=.0005,sxS=.001,fundS=.0001)
SEV =dict(feeL=.001,slipL=.0015,sxL=.005,fundL=.0003,feeS=.001,slipS=.0015,sxS=.005,fundS=.0003)
S=[("costes","base 0,08 % (referencia)",{}),
("costes","costes realistas",REAL),
("costes","costes severos",SEV),
("mano","perfecta, stop puesto al entrar",dict(fbL=1)),
("mano","1 h de retraso",dict(fbL=1,delay=1,valid=1)),
("mano","3 h de retraso",dict(fbL=1,delay=3,valid=3)),
("mano","duermes 00-08, entras al despertar",dict(fbL=1,act="08-24",valid=8)),
("mano","duermes 00-08, saltas señales nocturnas",dict(fbL=1,act="08-24",valid=0)),
("mano","miras 4 veces al día",dict(fbL=1,act="4 veces",valid=8)),
("mano","miras 1 vez al día (09 h)",dict(fbL=1,act="1 vez",valid=24)),
("errores","pierdes 20 % de las señales",dict(fbL=1,pm=.2)),
("errores","olvidas 30 % de los cambios de stop",dict(fbL=1,pf=.3)),
("conjunto","A: realista a mano",dict(REAL,fbL=1,act="4 veces",valid=8,pm=.1,pf=.2)),
("conjunto","B: malo",dict(SEV,fbL=1,act="4 veces",valid=8,pm=.2,pf=.3)),
("conjunto","A a mitad de riesgo",dict(REAL,fbL=1,act="4 veces",valid=8,pm=.1,pf=.2,risk=.5)),
("conjunto","B a mitad de riesgo",dict(SEV,fbL=1,act="4 veces",valid=8,pm=.2,pf=.3,risk=.5)),
]
rows=[]
for g,name,kw in S:
    nseed=500 if (kw.get("pm",0) or kw.get("pf",0)) else 1
    for tf in TFS:
        rs=[sim(tf,seed=s,**kw) for s in range(nseed)]
        for per,a in (("2017-26","2017-08-17"),("2024-26","2024-01-01"),("2026","2026-01-01")):
            M=pd.DataFrame([met(r,a) for r in rs])
            rows.append(dict(grupo=g,escenario=name,tf=tf,periodo=per,cagr=M.cagr.median(),cagr_p5=M.cagr.quantile(.05),ret=M.ret.median(),dd=M.dd.median(),dd_p5=M.dd.quantile(.05),n=M.n.median(),p_perdida=(M.ret<0).mean()))
R=pd.DataFrame(rows); R.to_csv("estres_escenarios.csv",index=False)
for per in ("2017-26","2024-26","2026"):
    print("=====",per," (anual% / dd%  ; en 2026 = rent%)")
    for g,name,_ in S:
        x=R[(R.periodo==per)&(R.escenario==name)].set_index("tf")
        col="ret" if per=="2026" else "cagr"
        print(f"{name:42s} "+" | ".join(f"{t}: {x.loc[t,col]:6.1f} / {x.loc[t,'dd']:6.1f} (p5 {x.loc[t,'dd_p5']:.0f}, pl {x.loc[t,'p_perdida']*100:.0f}%) n{x.loc[t,'n']:.0f}" for t in TFS))
