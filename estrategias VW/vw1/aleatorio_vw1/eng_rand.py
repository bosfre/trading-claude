"""Copia de backtest_vw1/eng_vw.joint (VW1: LONG V10 + SHORT W10, una posición) con una sola novedad: salida aleatoria opcional.
F[5]=1: el LONG no usa stop, trailing ni TP; sale en la apertura de la barra entrada+durL[k] (k = número de LONG abiertos hasta ahora).
F[6]=1: igual para el SHORT (sin stop, trailing ni toma parcial), con durS.
El tamaño de la posición se calcula igual que en VW1 (riesgo / distancia al stop inicial), así que solo cambia CUÁNDO se sale.
Con F[5]=F[6]=0 es idéntico a eng_vw.joint (comprobado en pruebas_aleatorias.py). Motivo de salida 4 = salida por tiempo."""
import numpy as np
from numba import njit

@njit(cache=True)
def joint(o, h, l, c, atrL, leL, warmL, atrS, sS, PL, PS, F, durL, durS):
    n = len(c)
    eqc = np.ones(n); posa = np.zeros(n, dtype=np.int8)
    tr = np.zeros((n // 2 + 10, 10)); nt = 0
    k_init = PL[0]; k_tr = PL[1]; riskL = PL[2]; mlevL = PL[3]; tp_atr = PL[4]; feeL = PL[5]; slipL = PL[6]; sxL = PL[7]; fundL = PL[8]
    mS = PS[0]; riskS = PS[1]; mlevS = PS[2]; tpf = PS[3]; tpm = PS[4]; feeS = PS[5]; slipS = PS[6]; fundS = PS[7]
    enL = F[0] > 0; enS = F[1] > 0; strict = F[2] > 0; fbL = F[3] > 0; flip = F[4] > 0
    rxL = F[5] > 0; rxS = F[6] > 0; kL = 0; kS = 0; xbar = 0
    eq = 1.0; pos = 0
    units = 0.0; ef = 0.0; stop = 0.0; ext = 0.0; tp = 0.0
    qrem = 0.0; entry = 0.0; stp = 0.0; lo = 0.0; tpl = 0.0; tpq = 0.0; partial = False
    eqb = 1.0; ei = 0; szf = 0.0
    nconf = 0; ignL = 0; ignS = 0
    for i in range(n):
        pos_prev = pos; flipped = False
        sigL = False; sigS = False
        if i >= 1:
            sigL = enL and i >= warmL and leL[i - 1] and (not np.isnan(atrL[i - 1])) and atrL[i - 1] > 0
            sigS = enS and sS[i - 1] and (not np.isnan(atrS[i - 1])) and atrS[i - 1] > 0
        # ---- (a) salidas del LONG en la apertura: stop con gap, objetivo TP ----
        if pos == 1:
            ex = False; fill = 0.0; rs = 1
            if rxL:
                if i >= xbar:
                    fill = o[i] * (1 - slipL); ex = True; rs = 4
            elif o[i] <= stop:
                fill = o[i] * (1 - slipL - sxL); ex = True; rs = 0
            elif tp > 0 and i > ei and c[i - 1] >= tp:
                fill = o[i] * (1 - slipL); ex = True; rs = 3
            elif flip and sigS and (not sigL):
                fill = o[i] * (1 - slipL); ex = True; rs = 8
            if ex:
                eq = eq + units * (fill - ef) - units * fill * feeL
                tr[nt, 0] = ei; tr[nt, 1] = i; tr[nt, 2] = 1; tr[nt, 3] = ef; tr[nt, 4] = fill; tr[nt, 5] = eq / eqb - 1.0
                tr[nt, 6] = eq - eqb; tr[nt, 7] = rs; tr[nt, 8] = eqb; tr[nt, 9] = szf; nt += 1
                pos = 0; units = 0.0
                if rs == 8: flipped = True
        elif pos == -1 and rxS and i >= xbar:
            xf = o[i] * (1 + slipS)
            eq = eq + qrem * (entry - xf) - feeS * qrem * xf
            tr[nt, 0] = ei; tr[nt, 1] = i; tr[nt, 2] = -1; tr[nt, 3] = entry; tr[nt, 4] = xf; tr[nt, 5] = eq / eqb - 1.0
            tr[nt, 6] = eq - eqb; tr[nt, 7] = 4; tr[nt, 8] = eqb; tr[nt, 9] = szf; nt += 1
            pos = 0; qrem = 0.0
        elif pos == -1 and flip and sigL and (not sigS):
            xf = o[i] * (1 + slipS)
            eq = eq + qrem * (entry - xf) - feeS * qrem * xf
            tr[nt, 0] = ei; tr[nt, 1] = i; tr[nt, 2] = -1; tr[nt, 3] = entry; tr[nt, 4] = xf; tr[nt, 5] = eq / eqb - 1.0
            tr[nt, 6] = eq - eqb; tr[nt, 7] = 8; tr[nt, 8] = eqb; tr[nt, 9] = szf; nt += 1
            pos = 0; qrem = 0.0; flipped = True
        # ---- (b) entradas (solo plano) ----
        if pos == 0:
            allow = (pos_prev == 0) or (not strict) or flipped
            if allow:
                if sigL and sigS:
                    nconf += 1
                elif sigL:
                    epx = o[i]; sdv = k_init * atrL[i - 1] / epx
                    sz = riskL / sdv
                    if sz > mlevL: sz = mlevL
                    if sz > 0 and eq > 0:
                        pos = 1; szf = sz; eqb = eq; ei = i
                        ef = epx * (1 + slipL)
                        notional = sz * eq; units = notional / ef; eq = eq - notional * feeL
                        stop = ef - k_init * atrL[i - 1]; ext = ef
                        tp = (ef + tp_atr * atrL[i - 1]) if tp_atr > 0 else 0.0
                        if rxL:
                            xbar = i + durL[kL % len(durL)]; kL += 1
                elif sigS:
                    j = i - 1; a0 = atrS[j]
                    entry = o[i] * (1 - slipS); stp = c[j] + mS * a0; dist = mS * a0 / c[j]
                    notional = min(mlevS * eq, riskS * eq / dist)
                    if notional > 0 and eq > 0:
                        pos = -1; szf = notional / eq; eqb = eq; ei = i
                        qrem = notional / entry; eq = eq - feeS * notional
                        lo = o[i]; partial = False
                        if rxS:
                            xbar = i + durS[kS % len(durS)]; kS += 1
                        if tpf > 0:
                            tpl = c[j] - tpm * a0; tpq = qrem * tpf
                        else:
                            tpl = 0.0; tpq = 0.0
            else:
                if pos_prev == 1 and sigS and (not flip): ignS += 1
                if pos_prev == -1 and sigL and (not flip): ignL += 1
        if pos != 0 and pos_prev == pos:
            # señales ignoradas por posición contraria (cuenta de barras con señal)
            if pos == 1 and sigS: ignS += 1
            if pos == -1 and sigL: ignL += 1
        # ---- (c)+(d) gestión intrabarra de la posición abierta ----
        if pos == 1:
            if (not rxL) and (i > ei or fbL) and l[i] <= stop:
                fill = min(stop, o[i]) * (1 - slipL - sxL)
                eq = eq + units * (fill - ef) - units * fill * feeL
                tr[nt, 0] = ei; tr[nt, 1] = i; tr[nt, 2] = 1; tr[nt, 3] = ef; tr[nt, 4] = fill; tr[nt, 5] = eq / eqb - 1.0
                tr[nt, 6] = eq - eqb; tr[nt, 7] = 0; tr[nt, 8] = eqb; tr[nt, 9] = szf; nt += 1
                pos = 0; units = 0.0
                eqc[i] = eq
            else:
                eq -= fundL * units * c[i]
                if h[i] > ext: ext = h[i]
                if not np.isnan(atrL[i]):
                    ns = ext - k_tr * atrL[i]
                    if ns > stop: stop = ns
                eqc[i] = eq + units * (c[i] - ef)
        elif pos == -1:
            hit = False; xr = 0.0
            if rxS:
                hit = False
            elif o[i] >= stp:
                xr = o[i]; hit = True
            elif h[i] >= stp:
                xr = stp; hit = True
            if hit:
                xf = xr * (1 + slipS)
                eq = eq + qrem * (entry - xf) - feeS * qrem * xf
                tr[nt, 0] = ei; tr[nt, 1] = i; tr[nt, 2] = -1; tr[nt, 3] = entry; tr[nt, 4] = xf; tr[nt, 5] = eq / eqb - 1.0
                tr[nt, 6] = eq - eqb; tr[nt, 7] = 0; tr[nt, 8] = eqb; tr[nt, 9] = szf; nt += 1
                pos = 0; qrem = 0.0
                eqc[i] = eq
            else:
                if tpq > 0 and (not partial) and (not rxS):
                    px = -1.0
                    if o[i] <= tpl: px = o[i]
                    elif l[i] <= tpl: px = tpl
                    if px > 0:
                        xfp = px * (1 + slipS)
                        eq = eq + tpq * (entry - xfp) - feeS * tpq * xfp
                        qrem -= tpq; partial = True
                eq -= fundS * qrem * c[i]
                if l[i] < lo: lo = l[i]
                ns = lo + mS * atrS[i]
                if ns < stp: stp = ns
                eqc[i] = eq + qrem * (entry - c[i])
        else:
            eqc[i] = eq
        posa[i] = pos
    # ---- fin de datos: cierra lo abierto al cierre de la última barra ----
    if pos != 0:
        if pos == 1:
            fill = c[n - 1] * (1 - slipL)
            eq = eq + units * (fill - ef) - units * fill * feeL
            tr[nt, 0] = ei; tr[nt, 1] = n - 1; tr[nt, 2] = 1; tr[nt, 3] = ef; tr[nt, 4] = fill
        else:
            xf = c[n - 1] * (1 + slipS)
            eq = eq + qrem * (entry - xf) - feeS * qrem * xf
            tr[nt, 0] = ei; tr[nt, 1] = n - 1; tr[nt, 2] = -1; tr[nt, 3] = entry; tr[nt, 4] = xf
        tr[nt, 5] = eq / eqb - 1.0; tr[nt, 6] = eq - eqb; tr[nt, 7] = 2; tr[nt, 8] = eqb; tr[nt, 9] = szf; nt += 1
        eqc[n - 1] = eq
    return eqc, posa, tr[:nt], np.array([nconf, ignL, ignS])


