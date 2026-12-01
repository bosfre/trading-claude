from lib import *
S={"base":{}}
SEV=dict(feeL=.001,slipL=.0015,sxL=.005,fundL=.0003,feeS=.001,slipS=.0015,sxS=.005,fundS=.0003)
print("== descomposición de costes severos (anual % 2017-26 | 2024-26)")
grp={"solo comisión 0,10":dict(feeL=.001,feeS=.001),"solo slippage 0,15":dict(slipL=.0015,slipS=.0015),"solo stop +0,5":dict(sxL=.005,sxS=.005),"solo funding 0,03/8h":dict(fundL=.0003,fundS=.0003),"severos sin funding extremo":dict(SEV,fundL=.0001,fundS=.0001)}
for n,kw in grp.items():
    print(n," | ".join(f"{tf}: {met(sim(tf,**kw))['cagr']:.1f} / {met(sim(tf,**kw),'2024-01-01')['cagr']:.1f}" for tf in TFS))
