from lib import *
REAL=dict(feeL=.0005,slipL=.0005,sxL=.001,fundL=.0001,feeS=.0005,slipS=.0005,sxS=.001,fundS=.0001)
for tf in TFS:
    R=sim(tf,**dict(REAL,fbL=1,act="4 veces",valid=8)); t=R["tr"]; ei=t[:,0].astype(int)
    print(tf,"entradas por hora de Madrid:",pd.Series(MAD[ei]).value_counts().sort_index().to_dict(),"| solapes:",int((t[1:,0]<t[:-1,1]).sum()),
      "| equity = producto de operaciones:",abs(np.prod(1+t[:,3])/R["eq"][-1]-1)<1e-9,"| expo<=2:",t[:,4].max()<=2+1e-9)
for tf in TFS:
    n=[met(sim(tf,**dict(REAL,fbL=1,delay=d,valid=d)))["cagr"] for d in range(0,13)]
    print(tf,"CAGR con retraso 0..12 h:",[round(x) for x in n])
