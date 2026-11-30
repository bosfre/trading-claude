"""VW1 ejecutada sobre rejilla de 1H: señales/ATR de la temporalidad (1H/4H/1D), órdenes, stops y errores humanos hora a hora.
Con delay=0, siempre despierto y sin estrés reproduce eng_vw.joint (modelo 'pine').
Los stops viven en el exchange; 'actuar' (entrar, mover el stop, cerrar por TP del largo) solo ocurre en horas en que act[k] es True."""
import numpy as np
from numba import njit
# P: 0 kL,1 riskL,2 mlevL,3 tpL,4 feeL,5 slipL,6 sxL,7 fundL_h, 8 mS,9 riskS,10 mlevS,11 tpf,12 tpm,13 feeS,14 slipS,15 sxS,16 fundS_h,
#    17 fbL, 18 delay_h, 19 valid_h (caducidad de una entrada pendiente), 20 p_miss, 21 p_forget
@njit(cache=True)
def run(o,h,l,c,grp,last,act,cT,atrL,leL,warmL,atrS,sS,P,uMiss,uForg):
    n=len(c); eqh=np.ones(n); tr=np.zeros((n//2+10,6)); nt=0
    kL,riskL,mlevL,tpL,feeL,slipL,sxL,fundL=P[0],P[1],P[2],P[3],P[4],P[5],P[6],P[7]
    mS,riskS,mlevS,tpf,tpm,feeS,slipS,sxS,fundS=P[8],P[9],P[10],P[11],P[12],P[13],P[14],P[15],P[16]
    fbL=P[17]>0; delay=int(P[18]); valid=int(P[19]); pm=P[20]; pf=P[21]
    eq=1.0; pos=0; units=0.0; ef=0.0; stop=0.0; des=0.0; ext=0.0; tp=0.0; qrem=0.0; entry=0.0; stp=0.0; lo=0.0; tpl=0.0; tpq=0.0; partial=False
    eqb=1.0; ei=0; eg=0; szf=0.0; pend=0; pk=0; pg=0; upd=-1; tpx=-1; missed=0; nsig=0
    for k in range(n):
        # 1) mover stop si toca
        if pos!=0 and upd>=0 and k>=upd and act[k]:
            if pos==1: stop=max(stop,des)
            else: stp=min(stp,des)
            upd=-1
        # 2) salidas a la apertura
        ex=False; fill=0.0
        if pos==1:
            if o[k]<=stop and (fbL or grp[k]>eg): fill=o[k]*(1-slipL-sxL); ex=True
            elif tpx>=0 and k>=tpx and act[k]: fill=o[k]*(1-slipL); ex=True
            if ex:
                eq+=units*(fill-ef)-units*fill*feeL
        elif pos==-1 and o[k]>=stp:
            fill=o[k]*(1+slipS+sxS); ex=True
            eq+=qrem*(entry-fill)-feeS*qrem*fill
        if ex:
            tr[nt,0]=ei; tr[nt,1]=k; tr[nt,2]=pos; tr[nt,3]=eq/eqb-1; tr[nt,4]=szf; nt+=1; pos=0; units=0.0; qrem=0.0
        # 3) entrada pendiente
        if pend!=0:
            if k-pk>valid:
                pend=0; missed+=1
            elif pos==0 and k>=pk+delay and act[k]:
                a_L=atrL[pg]; a_S=atrS[pg]; late=k>pk
                if pend==1:
                    if (not late) or o[k]>cT[pg]-kL*a_L:
                        sz=min(mlevL, riskL/(kL*a_L/o[k]))
                        if sz>0 and eq>0:
                            pos=1; szf=sz; eqb=eq; ei=k; eg=grp[k]; ef=o[k]*(1+slipL); nt_=sz*eq; units=nt_/ef; eq-=nt_*feeL
                            stop=ef-kL*a_L; des=stop; ext=ef; tp=(ef+tpL*a_L) if tpL>0 else 0.0; upd=-1; tpx=-1
                    else: missed+=1
                else:
                    s0=cT[pg]+mS*a_S
                    if (not late) or o[k]<s0:
                        dist=mS*a_S/cT[pg]
                        if late: dist=max(s0-o[k],0.5*mS*a_S)/o[k]
                        notl=min(mlevS*eq, riskS*eq/dist)
                        if notl>0 and eq>0:
                            pos=-1; szf=notl/eq; eqb=eq; ei=k; eg=grp[k]; entry=o[k]*(1-slipS); stp=s0; des=s0; qrem=notl/entry; eq-=feeS*notl; lo=o[k]; partial=False
                            if tpf>0: tpl=cT[pg]-tpm*a_S; tpq=qrem*tpf
                            else: tpq=0.0
                            upd=-1
                    else: missed+=1
                pend=0
        # 4) dentro de la hora
        if pos==1:
            if (fbL or grp[k]>eg) and l[k]<=stop:
                fill=min(stop,o[k])*(1-slipL-sxL); eq+=units*(fill-ef)-units*fill*feeL
                tr[nt,0]=ei; tr[nt,1]=k; tr[nt,2]=1; tr[nt,3]=eq/eqb-1; tr[nt,4]=szf; nt+=1; pos=0; units=0.0; eqh[k]=eq
            else:
                eq-=fundL*units*c[k]; ext=max(ext,h[k]); eqh[k]=eq+units*(c[k]-ef)
        elif pos==-1:
            if h[k]>=stp:
                fill=max(stp,o[k])*(1+slipS+sxS); eq+=qrem*(entry-fill)-feeS*qrem*fill
                tr[nt,0]=ei; tr[nt,1]=k; tr[nt,2]=-1; tr[nt,3]=eq/eqb-1; tr[nt,4]=szf; nt+=1; pos=0; qrem=0.0; eqh[k]=eq
            else:
                if tpq>0 and not partial:
                    px=-1.0
                    if o[k]<=tpl: px=o[k]
                    elif l[k]<=tpl: px=tpl
                    if px>0:
                        x=px*(1+slipS); eq+=tpq*(entry-x)-feeS*tpq*x; qrem-=tpq; partial=True
                eq-=fundS*qrem*c[k]; lo=min(lo,l[k]); eqh[k]=eq+qrem*(entry-c[k])
        else:
            eqh[k]=eq
        # 5) cierre de vela de la temporalidad
        if last[k]:
            g=grp[k]
            if pos!=0:
                if not np.isnan(atrL[g] if pos==1 else atrS[g]):
                    nd = max(des, ext-kL*atrL[g]) if pos==1 else min(des, lo+mS*atrS[g])
                    if nd!=des:
                        des=nd
                        if uForg[g]>=pf and upd<0: upd=k+1+delay
                    elif upd<0 and des!=(stop if pos==1 else stp) and uForg[g]>=pf: upd=k+1+delay
                if pos==1 and tp>0 and cT[g]>=tp and tpx<0: tpx=k+1+delay
            else:
                sL = g>=warmL and leL[g] and (not np.isnan(atrL[g])) and atrL[g]>0
                sSh = sS[g] and (not np.isnan(atrS[g])) and atrS[g]>0
                if sL!=sSh:
                    nsig+=1
                    if uMiss[g]<pm: missed+=1
                    else: pend=1 if sL else -1; pk=k+1; pg=g
                elif sL and sSh: pend=0
    if pos!=0:
        if pos==1:
            fill=c[n-1]*(1-slipL); eq+=units*(fill-ef)-units*fill*feeL
        else:
            fill=c[n-1]*(1+slipS); eq+=qrem*(entry-fill)-feeS*qrem*fill
        tr[nt,0]=ei; tr[nt,1]=n-1; tr[nt,2]=pos; tr[nt,3]=eq/eqb-1; tr[nt,4]=szf; nt+=1; eqh[n-1]=eq
    return eqh,tr[:nt],missed,nsig
