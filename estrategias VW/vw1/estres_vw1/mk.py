import os
import pandas as pd
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R=pd.read_csv("estres_escenarios.csv")
def num(x,d=1): return f"{x:+.{d}f}".replace(".",",")
def tab(per,col):
    out=["| Escenario | 1H | 4H | 1D |","|---|---:|---:|---:|"]
    for name in R.escenario.drop_duplicates():
        x=R[(R.periodo==per)&(R.escenario==name)].set_index("tf")
        cells=[]
        for t in ("1h","4h","1d"):
            cells.append("sin operaciones" if x.loc[t,"n"]==0 else f"{num(x.loc[t,col])} % / {num(x.loc[t,'dd'])} %")
        out.append(f"| {name} | "+" | ".join(cells)+" |")
    return "\n".join(out)
def csvt(f,cols=None):
    T=pd.read_csv(f).round(1)
    if cols: T=T[cols]
    return "\n".join(["| "+" | ".join(T.columns)+" |","|"+"---|"*len(T.columns)]+["| "+" | ".join(str(v) for v in r)+" |" for r in T.astype(object).values])
S=pd.read_csv("estres_sin_mejores.csv").round(1)
Rk=pd.read_csv("estres_rachas.csv").round(1)
doc=f"""# VW1 — pruebas en condiciones adversas

Fecha: 2026-11-30. ETH 2017-08-17 → 2026-10-03. Parámetros de VW1 sin cambios; no se ha optimizado nada.

## Conclusión

- **1H es la que mejor aguanta en la mayoría de escenarios**, también ejecutada a mano revisando 4 veces al día. No gana en todos (p. ej. mirando 1 vez al día tiene más caída).
- **Con ejecución manual realista (escenario A) y mitad de riesgo**, 1H da en 2024-26 un 16,8 % anual con −14,6 % de caída (a riesgo completo 33,4 % / −27,2 %).
- **Con el escenario malo (B) la ventaja casi desaparece en 2024-26**: 1H +2,7 %, 4H −3,2 %, 1D +0,1 % anual a mitad de riesgo.
- **El resultado depende de pocas operaciones grandes**: sin las 5 mejores de 2024-26, las tres temporalidades pierden.
- **1D no es claramente más cómoda a mano**: su vela cierra a las 01:00-02:00 de España y la caída empeora al entrar tarde.

## Método

Motor `eng_stress.py`: señales y ATR de cada temporalidad, órdenes y stops simulados vela a vela en 1H. Sin estrés reproduce VW1: 1H exacta (14.990 %), 4H 6.087 % frente a 6.026 %, 1D 3.535 % frente a 3.506 % (la caída de 1D se mide cada hora: −28,3 % frente a −27,5 %).

Supuestos (elegidos, no medidos en un exchange):

| Costes | Comisión/lado | Slippage/lado | Extra en stops | Funding cada 8 h (pagado en los dos lados) |
|---|---:|---:|---:|---:|
| Base | 0,08 % | 0 | 0 | 0 |
| Realistas | 0,05 % | 0,05 % | 0,10 % | 0,01 % |
| Severos | 0,10 % | 0,15 % | 0,50 % | 0,03 % |

Ejecución manual: el stop queda puesto en el exchange al entrar; entrar, mover el stop y cerrar por el objetivo del largo solo ocurre cuando miras (hora de Madrid). «4 veces» = 08, 14, 19 y 23 h. Una señal sigue valiendo 8 h (24 h con 1 vez al día) si el precio no ha cruzado el stop inicial; el tamaño del corto se recalcula con la distancia real al stop. Escenario A = costes realistas + 4 veces + 10 % de señales perdidas + 20 % de cambios de stop olvidados. Escenario B = costes severos + 4 veces + 20 % + 30 %. Con azar: mediana de 500 simulaciones.

## Escenarios: anual / caída máxima

### 2017-08 → 2026-10
{tab("2017-26","cagr")}

### 2024-01 → 2026-10
{tab("2024-26","cagr")}

### 2026 hasta el 3 de octubre (rentabilidad del periodo / caída)
{tab("2026","ret")}

## Qué coste hace daño

Con los costes severos de uno en uno (anual 2024-26, 1H / 4H / 1D): solo comisión 53,5 / 31,0 / 28,9; solo slippage 37,4 / 21,3 / 21,0; solo extra en stops 35,5 / 14,9 / 15,8; solo funding 40,0 / 19,0 / 19,4. Todos juntos salvo funding (que queda en 0,01 %): 13,8 / 0,2 / 3,6.

## Retraso fijo de 0 a 12 horas (costes realistas, anual 2017-26)

1H: 62, 53, 54, 53, 58, 48, 52, 54, 51, 44, 40, 41, 41. 4H: 48, 43, 44, 43, 42, 43, 42, 43, 40, 42, 39, 33, 32. 1D: 41, 44, 41, 39, 35, 35, 36, 36, 40, 37, 35, 32, 32. Los saltos de pocos puntos entre horas vecinas son ruido.

## Parámetros movidos ±20 % al azar (300 combinaciones, costes realistas)

{csvt("estres_parametros.csv")}

Los parámetros actuales quedan por encima de la mayoría de sus variaciones (91 % en 1H 2017-26): conviene esperar algo más cercano a la mediana que a la base.

## Sin las mejores operaciones (anual, costes realistas, 4 veces)

{csvt("estres_sin_mejores.csv")}

## Rachas y peores tramos (costes realistas, 4 veces)

{csvt("estres_rachas.csv",["tf","riesgo","dd","racha_perdedoras","dias_sin_maximo","peor_3m","peor_6m","peor_12m","neg_12m","expo_max","expo_p90"])}

## Próximos 12 meses (remuestreo de operaciones 2024-26)

20.000 muestras; asume operaciones independientes. «Ventaja a la mitad» y «sin ventaja» recortan la media sin cambiar la dispersión; son hipótesis, no previsiones.

{csvt("estres_12meses.csv")}

## Límites

- Simulación horaria en Python; no es TradingView ni ejecución real. VW1 sigue sin contrastarse en TradingView según el repositorio.
- No se modelan caídas del exchange, liquidaciones ni órdenes rechazadas. Con exposición 2x, un salto del 20 % que pase por encima del stop costaría un 40 %.
- El funding real no siempre lo paga el corto; aquí se carga a ambos lados.
- A mano tu posición puede diferir de la que muestre TradingView (entradas tardías, otro stop).
- No hay datos posteriores al 3 de octubre de 2026.

## Archivos

Código y CSV en [`estres_vw1/`](estres_vw1/).
"""
open(os.path.join("..","informe_VW1_estres.md"),"w",encoding="utf-8").write(doc)
