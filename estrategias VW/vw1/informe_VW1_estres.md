# VW1 — pruebas en condiciones adversas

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
| Escenario | 1H | 4H | 1D |
|---|---:|---:|---:|
| base 0,08 % (referencia) | +73,3 % / -24,8 % | +57,1 % / -26,7 % | +48,2 % / -28,3 % |
| costes realistas | +61,9 % / -28,4 % | +47,7 % / -27,6 % | +40,5 % / -32,8 % |
| costes severos | +29,8 % / -48,6 % | +18,6 % / -45,2 % | +15,9 % / -49,7 % |
| perfecta, stop puesto al entrar | +73,3 % / -24,8 % | +57,1 % / -26,7 % | +48,2 % / -28,3 % |
| 1 h de retraso | +62,6 % / -28,6 % | +52,0 % / -27,5 % | +52,5 % / -28,8 % |
| 3 h de retraso | +62,1 % / -28,2 % | +51,7 % / -29,5 % | +45,7 % / -33,9 % |
| duermes 00-08, entras al despertar | +74,5 % / -25,5 % | +53,8 % / -26,3 % | +47,3 % / -36,6 % |
| duermes 00-08, saltas señales nocturnas | +63,6 % / -27,2 % | +46,9 % / -39,6 % | sin operaciones |
| miras 4 veces al día | +63,5 % / -25,3 % | +52,5 % / -27,1 % | +44,2 % / -36,6 % |
| miras 1 vez al día (09 h) | +57,0 % / -39,9 % | +53,7 % / -28,2 % | +42,0 % / -35,0 % |
| pierdes 20 % de las señales | +69,1 % / -25,2 % | +54,4 % / -26,6 % | +43,4 % / -27,5 % |
| olvidas 30 % de los cambios de stop | +73,2 % / -24,8 % | +58,8 % / -26,7 % | +49,6 % / -28,0 % |
| A: realista a mano | +52,3 % / -30,0 % | +43,8 % / -30,0 % | +36,8 % / -38,1 % |
| B: malo | +24,0 % / -51,0 % | +17,6 % / -49,5 % | +14,7 % / -49,6 % |
| A a mitad de riesgo | +25,6 % / -17,7 % | +22,1 % / -16,1 % | +18,5 % / -22,6 % |
| B a mitad de riesgo | +12,8 % / -31,6 % | +10,3 % / -26,0 % | +8,0 % / -30,2 % |

### 2024-01 → 2026-10
| Escenario | 1H | 4H | 1D |
|---|---:|---:|---:|
| base 0,08 % (referencia) | +55,6 % / -21,5 % | +32,5 % / -26,7 % | +30,1 % / -28,3 % |
| costes realistas | +40,5 % / -22,7 % | +22,8 % / -27,6 % | +22,4 % / -32,8 % |
| costes severos | +6,0 % / -44,7 % | -6,8 % / -45,0 % | -2,2 % / -49,7 % |
| perfecta, stop puesto al entrar | +55,6 % / -21,5 % | +32,5 % / -26,7 % | +30,1 % / -28,3 % |
| 1 h de retraso | +46,3 % / -27,0 % | +26,5 % / -27,5 % | +38,6 % / -28,8 % |
| 3 h de retraso | +45,5 % / -28,2 % | +21,8 % / -29,5 % | +29,2 % / -33,9 % |
| duermes 00-08, entras al despertar | +58,4 % / -23,9 % | +28,0 % / -26,3 % | +33,0 % / -36,6 % |
| duermes 00-08, saltas señales nocturnas | +39,9 % / -27,2 % | +10,4 % / -39,6 % | sin operaciones |
| miras 4 veces al día | +44,8 % / -25,3 % | +23,6 % / -27,1 % | +33,0 % / -36,6 % |
| miras 1 vez al día (09 h) | +37,4 % / -30,2 % | +24,1 % / -28,2 % | +33,5 % / -35,0 % |
| pierdes 20 % de las señales | +53,6 % / -23,2 % | +33,3 % / -26,5 % | +29,7 % / -26,8 % |
| olvidas 30 % de los cambios de stop | +55,5 % / -21,6 % | +31,9 % / -26,7 % | +28,4 % / -27,7 % |
| A: realista a mano | +33,4 % / -27,2 % | +15,9 % / -30,0 % | +23,9 % / -37,4 % |
| B: malo | +3,7 % / -40,5 % | -9,1 % / -46,8 % | +0,4 % / -47,2 % |
| A a mitad de riesgo | +16,8 % / -14,6 % | +9,4 % / -16,1 % | +12,4 % / -22,4 % |
| B a mitad de riesgo | +2,7 % / -22,7 % | -3,2 % / -25,4 % | +0,1 % / -29,1 % |

### 2026 hasta el 3 de octubre (rentabilidad del periodo / caída)
| Escenario | 1H | 4H | 1D |
|---|---:|---:|---:|
| base 0,08 % (referencia) | +30,0 % / -21,1 % | +20,8 % / -24,7 % | -3,2 % / -21,1 % |
| costes realistas | +18,9 % / -22,5 % | +11,4 % / -26,6 % | -10,5 % / -23,7 % |
| costes severos | -15,2 % / -37,4 % | -17,2 % / -36,2 % | -34,2 % / -36,5 % |
| perfecta, stop puesto al entrar | +30,0 % / -21,1 % | +20,8 % / -24,7 % | -3,2 % / -21,1 % |
| 1 h de retraso | +33,8 % / -22,4 % | +23,5 % / -24,8 % | +0,3 % / -19,6 % |
| 3 h de retraso | +32,3 % / -22,8 % | +15,8 % / -21,7 % | -6,0 % / -21,1 % |
| duermes 00-08, entras al despertar | +48,7 % / -21,4 % | +18,3 % / -24,8 % | -5,1 % / -23,8 % |
| duermes 00-08, saltas señales nocturnas | +19,9 % / -27,2 % | -12,2 % / -29,8 % | sin operaciones |
| miras 4 veces al día | +38,9 % / -22,9 % | +18,3 % / -25,4 % | -5,1 % / -23,8 % |
| miras 1 vez al día (09 h) | +50,7 % / -21,0 % | +9,2 % / -22,9 % | -6,0 % / -22,2 % |
| pierdes 20 % de las señales | +27,3 % / -21,1 % | +16,9 % / -24,0 % | -0,8 % / -21,1 % |
| olvidas 30 % de los cambios de stop | +29,9 % / -21,1 % | +20,7 % / -24,8 % | -0,9 % / -22,5 % |
| A: realista a mano | +27,6 % / -24,3 % | +9,2 % / -27,1 % | -8,2 % / -25,4 % |
| B: malo | -7,4 % / -30,4 % | -17,9 % / -36,1 % | -27,0 % / -35,1 % |
| A a mitad de riesgo | +13,2 % / -13,1 % | +6,0 % / -14,8 % | -5,5 % / -15,1 % |
| B a mitad de riesgo | -4,3 % / -16,6 % | -8,1 % / -19,8 % | -16,7 % / -21,6 % |

## Qué coste hace daño

Con los costes severos de uno en uno (anual 2024-26, 1H / 4H / 1D): solo comisión 53,5 / 31,0 / 28,9; solo slippage 37,4 / 21,3 / 21,0; solo extra en stops 35,5 / 14,9 / 15,8; solo funding 40,0 / 19,0 / 19,4. Todos juntos salvo funding (que queda en 0,01 %): 13,8 / 0,2 / 3,6.

## Retraso fijo de 0 a 12 horas (costes realistas, anual 2017-26)

1H: 62, 53, 54, 53, 58, 48, 52, 54, 51, 44, 40, 41, 41. 4H: 48, 43, 44, 43, 42, 43, 42, 43, 40, 42, 39, 33, 32. 1D: 41, 44, 41, 39, 35, 35, 36, 36, 40, 37, 35, 32, 32. Los saltos de pocos puntos entre horas vecinas son ruido.

## Parámetros movidos ±20 % al azar (300 combinaciones, costes realistas)

| tf | periodo | base_cagr | med_cagr | p5_cagr | base_dd | med_dd | p5_dd | pct_perdida | pct_peor_que_base |
|---|---|---|---|---|---|---|---|---|---|
| 1h | 2017-26 | 61.9 | 51.2 | 38.5 | -28.4 | -31.1 | -44.9 | 0.0 | 91.0 |
| 1h | 2024-26 | 40.5 | 39.0 | 18.1 | -22.7 | -29.3 | -42.3 | 0.0 | 53.3 |
| 4h | 2017-26 | 47.7 | 42.2 | 33.8 | -27.6 | -32.4 | -47.5 | 0.0 | 85.3 |
| 4h | 2024-26 | 22.8 | 18.8 | 2.5 | -27.6 | -32.4 | -47.5 | 4.0 | 66.0 |
| 1d | 2017-26 | 40.5 | 36.5 | 27.1 | -32.8 | -35.5 | -47.4 | 0.0 | 77.7 |
| 1d | 2024-26 | 22.4 | 11.7 | -3.0 | -32.8 | -34.9 | -47.1 | 9.0 | 86.3 |

Los parámetros actuales quedan por encima de la mayoría de sus variaciones (91 % en 1H 2017-26): conviene esperar algo más cercano a la mediana que a la base.

## Sin las mejores operaciones (anual, costes realistas, 4 veces)

| tf | periodo | quitadas | ops | cagr |
|---|---|---|---|---|
| 1h | 2017-26 | 0 | 262 | 53.3 |
| 1h | 2017-26 | 3 | 262 | 42.2 |
| 1h | 2017-26 | 5 | 262 | 36.1 |
| 1h | 2017-26 | 10 | 262 | 22.7 |
| 1h | 2024-26 | 0 | 91 | 32.1 |
| 1h | 2024-26 | 3 | 91 | 6.6 |
| 1h | 2024-26 | 5 | 91 | -6.3 |
| 1h | 2024-26 | 10 | 91 | -24.9 |
| 4h | 2017-26 | 0 | 323 | 43.5 |
| 4h | 2017-26 | 3 | 323 | 33.3 |
| 4h | 2017-26 | 5 | 323 | 27.3 |
| 4h | 2017-26 | 10 | 323 | 14.5 |
| 4h | 2024-26 | 0 | 114 | 13.5 |
| 4h | 2024-26 | 3 | 114 | -9.5 |
| 4h | 2024-26 | 5 | 114 | -20.4 |
| 4h | 2024-26 | 10 | 114 | -35.1 |
| 1d | 2017-26 | 0 | 216 | 36.6 |
| 1d | 2017-26 | 3 | 216 | 24.8 |
| 1d | 2017-26 | 5 | 216 | 18.8 |
| 1d | 2017-26 | 10 | 216 | 6.7 |
| 1d | 2024-26 | 0 | 68 | 24.8 |
| 1d | 2024-26 | 3 | 68 | -5.4 |
| 1d | 2024-26 | 5 | 68 | -15.2 |
| 1d | 2024-26 | 10 | 68 | -26.7 |

## Rachas y peores tramos (costes realistas, 4 veces)

| tf | riesgo | dd | racha_perdedoras | dias_sin_maximo | peor_3m | peor_6m | peor_12m | neg_12m | expo_max | expo_p90 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1h | 1.0 | -30.0 | 7 | 465 | -20.5 | -23.1 | -22.7 | 9.2 | 2.0 | 1.6 |
| 1h | 0.5 | -18.1 | 7 | 437 | -11.5 | -14.5 | -13.4 | 6.2 | 2.0 | 0.8 |
| 4h | 1.0 | -29.9 | 9 | 364 | -24.3 | -25.2 | -18.6 | 6.5 | 2.0 | 1.0 |
| 4h | 0.5 | -16.1 | 9 | 323 | -13.1 | -13.2 | -8.5 | 3.8 | 1.3 | 0.5 |
| 1d | 1.0 | -39.8 | 10 | 582 | -22.8 | -26.6 | -31.5 | 12.0 | 2.0 | 1.9 |
| 1d | 0.5 | -24.0 | 10 | 510 | -12.1 | -15.7 | -19.0 | 10.6 | 1.7 | 0.9 |

## Próximos 12 meses (remuestreo de operaciones 2024-26)

20.000 muestras; asume operaciones independientes. «Ventaja a la mitad» y «sin ventaja» recortan la media sin cambiar la dispersión; son hipótesis, no previsiones.

| tf | riesgo | caso | ops_año | ret_med | ret_p5 | p_perder | dd_med | dd_p5 | p_dd20 |
|---|---|---|---|---|---|---|---|---|---|
| 1h | 0.5 | como 2024-26 | 33 | 15.0 | -12.4 | 21.1 | -10.4 | -20.0 | 5.0 |
| 1h | 0.5 | ventaja a la mitad | 33 | 6.7 | -18.7 | 35.6 | -12.8 | -24.2 | 14.0 |
| 1h | 0.5 | sin ventaja | 33 | -1.0 | -24.6 | 52.3 | -15.8 | -28.6 | 28.1 |
| 1h | 1.0 | como 2024-26 | 33 | 29.6 | -23.6 | 22.2 | -19.6 | -35.7 | 47.8 |
| 1h | 1.0 | ventaja a la mitad | 33 | 12.8 | -33.5 | 36.5 | -23.6 | -41.9 | 66.6 |
| 1h | 1.0 | sin ventaja | 33 | -1.9 | -42.2 | 52.2 | -28.3 | -48.1 | 80.8 |
| 4h | 0.5 | como 2024-26 | 41 | 6.9 | -18.8 | 35.7 | -12.9 | -23.9 | 13.6 |
| 4h | 0.5 | ventaja a la mitad | 41 | 2.8 | -21.9 | 44.2 | -14.5 | -26.3 | 20.9 |
| 4h | 0.5 | sin ventaja | 41 | -1.2 | -24.9 | 52.6 | -16.1 | -28.7 | 29.6 |
| 4h | 1.0 | como 2024-26 | 41 | 10.8 | -35.0 | 38.6 | -24.6 | -42.7 | 70.3 |
| 4h | 1.0 | ventaja a la mitad | 41 | 4.1 | -39.0 | 45.6 | -26.7 | -45.4 | 77.2 |
| 4h | 1.0 | sin ventaja | 41 | -2.3 | -42.7 | 52.5 | -28.9 | -48.3 | 82.8 |
| 1d | 0.5 | como 2024-26 | 25 | 10.9 | -15.1 | 28.1 | -10.4 | -20.2 | 5.4 |
| 1d | 0.5 | ventaja a la mitad | 25 | 4.5 | -19.9 | 40.3 | -12.6 | -23.9 | 13.4 |
| 1d | 0.5 | sin ventaja | 25 | -1.5 | -24.5 | 52.9 | -15.2 | -27.5 | 25.8 |
| 1d | 1.0 | como 2024-26 | 25 | 21.9 | -26.5 | 27.8 | -18.8 | -35.0 | 44.5 |
| 1d | 1.0 | ventaja a la mitad | 25 | 9.0 | -34.3 | 40.1 | -22.7 | -40.5 | 61.8 |
| 1d | 1.0 | sin ventaja | 25 | -2.6 | -41.3 | 52.8 | -26.9 | -45.8 | 76.6 |

## Límites

- Simulación horaria en Python; no es TradingView ni ejecución real. VW1 sigue sin contrastarse en TradingView según el repositorio.
- No se modelan caídas del exchange, liquidaciones ni órdenes rechazadas. Con exposición 2x, un salto del 20 % que pase por encima del stop costaría un 40 %.
- El funding real no siempre lo paga el corto; aquí se carga a ambos lados.
- A mano tu posición puede diferir de la que muestre TradingView (entradas tardías, otro stop).
- No hay datos posteriores al 3 de octubre de 2026.

## Archivos

Código y CSV en [`estres_vw1/`](estres_vw1/).
