# VW1 contra entradas y salidas al azar

Fecha: 2026-12-04. Estrategia: VW1 (LONG V10 + SHORT W10) sin ningún cambio. Pre-registro escrito antes de ejecutar: [`prereg_aleatorio.txt`](prereg_aleatorio.txt).

## Conclusión

1. **El sistema completo sí gana al azar.** Contra entradas y salidas al azar (prueba 3), VW1 queda por encima del 99 % (1H), 96 % (4H) y 94 % (1D) de las simulaciones en 2024 → 2026-10. El azar puro pierde en mediana un 9-10 % al año con caídas del 50 %. VW1 gana un 27-48 % al año con caídas del 22-29 %. Su beneficio no es solo que ETH haya subido.
2. **Lo que más aporta es la salida, sobre todo la del SHORT.** Con las entradas reales y salidas al azar (prueba 2c), VW1 supera al 99 % (1H) y al 100 % (4H) del azar, y al 79 % en 1D. Sin el stop Chandelier, el SHORT pasa a caídas medianas del 51-63 % en 1H y 4H. Veredicto: **ventaja clara**. La salida del LONG (stop/trailing de 5 ATR + objetivo) se queda en **indicio**: 97 / 83 / 70.
3. **La entrada del SHORT ayuda, pero no en 4H.** Prueba 1b: 96 (1H), 57 (4H) y 91 (1D). Veredicto: **indicio**. Coincide con lo que ya se sabía: en 4H el SHORT es el eslabón débil.
4. **La entrada del LONG (ruptura Donchian 140 h) no gana al azar fuera de muestra.** Prueba 1a: 82 / 68 / 40. Y si el azar solo puede comprar cuando el filtro de tendencia lo permite (prueba 4a), VW1 queda en 54 / 38 / 29: **comprar en una barra cualquiera con el filtro activo ha dado igual o mejor resultado que esperar a la ruptura**. El mérito del LONG está en el **filtro** (ETH y BTC por encima de su EMA de 800 h) y en la **salida**, no en el gatillo.
5. **En TRAIN (2017-2021) todo sale casi al percentil 100**, incluida la entrada LONG (99 / 99 / 96). Ahí se eligieron los parámetros, así que esas cifras no prueban nada. La diferencia con el tramo OOS es la señal habitual de que parte del resultado histórico es ajuste.

**Qué significa:** VW1 tiene ventaja real como conjunto, y esa ventaja viene sobre todo de **cuándo opera** (el filtro de tendencia) y de **cómo sale** (los stops). La ruptura que dispara la compra del LONG no ha demostrado aportar nada fuera de muestra. **Esto no obliga a cambiar nada.** Si se quisiera tocar la entrada LONG (por ejemplo, simplificarla), sería un estudio aparte, con su propio pre-registro y validación. Este estudio no ha elegido ni probado ninguna alternativa.

![Calmar OOS de VW1 frente al azar](grafico_aleatorio_OOS.png)

## Veredicto por prueba (criterio pre-registrado)

Número = percentil de VW1 real entre 1.000 simulaciones: el % de simulaciones al azar con peor Calmar (rentabilidad anual / caída máxima). Tramo OOS: 2024-01-01 → 2026-10-03.
- **Ventaja clara:** percentil ≥ 95 en al menos 2 de las 3 temporalidades.
- **Indicio:** percentil ≥ 80 en al menos 2 de las 3.
- **Sin ventaja demostrada:** el resto.

| Prueba | 1H | 4H | 1D | Veredicto |
|---|---:|---:|---:|---|
| 1a Entrada LONG al azar | 82 | 68 | 40 | Sin ventaja demostrada |
| 1b Entrada SHORT al azar | 96 | 57 | 91 | Indicio |
| 1c Entradas al azar (los dos lados) | 99 | 90 | 82 | Indicio |
| 4a Entrada LONG al azar dentro del filtro | 54 | 38 | 29 | Sin ventaja demostrada |
| 4b Entrada SHORT al azar dentro del filtro | 98 | 37 | 81 | Indicio |
| 4c Entradas al azar dentro del filtro (los dos lados) | 97 | 61 | 63 | Sin ventaja demostrada |
| 2a Salida LONG al azar | 97 | 83 | 70 | Indicio |
| 2b Salida SHORT al azar | 96 | 100 | 90 | Ventaja clara |
| 2c Salidas al azar (los dos lados) | 99 | 100 | 79 | Ventaja clara |
| 3 Todo al azar | 99 | 96 | 94 | Ventaja clara |

Cómo leer las pruebas 4: comparan el **gatillo** (ruptura de máximos o mínimos, pullback) contra el azar **dentro del mismo filtro**. Si el percentil es bajo, el filtro hace el trabajo y el gatillo no añade nada. En el SHORT, el gatillo aporta en 1H (98) y algo en 1D (81), y nada en 4H (37).

## Cifras en el tramo OOS (VW1 real frente a la mediana del azar)

Anual = rentabilidad anualizada; Caída = caída máxima; FB = factor de beneficio (ganancias / pérdidas).

| Prueba | TF | Anual real | Anual azar | Caída real | Caída azar | Calmar real | Calmar azar | FB real | FB azar |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1a | 1H | 47,7 % | 36,0 % | −22,1 % | −26,1 % | 2,16 | 1,36 | 1,66 | 1,53 |
| 1a | 4H | 29,0 % | 21,3 % | −26,9 % | −27,4 % | 1,08 | 0,77 | 1,36 | 1,33 |
| 1a | 1D | 27,3 % | 31,5 % | −28,7 % | −27,8 % | 0,95 | 1,14 | 1,37 | 1,56 |
| 1b | 1H | 47,7 % | 24,3 % | −22,1 % | −31,6 % | 2,16 | 0,76 | 1,66 | 1,36 |
| 1b | 4H | 29,0 % | 25,5 % | −26,9 % | −26,9 % | 1,08 | 0,95 | 1,36 | 1,37 |
| 1b | 1D | 27,3 % | 6,3 % | −28,7 % | −33,7 % | 0,95 | 0,19 | 1,37 | 1,10 |
| 4a | 1H | 47,7 % | 53,2 % | −22,1 % | −25,2 % | 2,16 | 2,10 | 1,66 | 1,84 |
| 4a | 4H | 29,0 % | 31,7 % | −26,9 % | −25,6 % | 1,08 | 1,22 | 1,36 | 1,45 |
| 4a | 1D | 27,3 % | 36,5 % | −28,7 % | −28,2 % | 0,95 | 1,28 | 1,37 | 1,63 |
| 2a | 1H | 47,7 % | 31,7 % | −22,1 % | −35,9 % | 2,16 | 0,89 | 1,66 | 1,38 |
| 2a | 4H | 29,0 % | 23,2 % | −26,9 % | −34,5 % | 1,08 | 0,68 | 1,36 | 1,27 |
| 2a | 1D | 27,3 % | 23,4 % | −28,7 % | −35,2 % | 0,95 | 0,65 | 1,37 | 1,30 |
| 2b | 1H | 47,7 % | 20,3 % | −22,1 % | −51,5 % | 2,16 | 0,40 | 1,66 | 1,25 |
| 2b | 4H | 29,0 % | −14,7 % | −26,9 % | −62,7 % | 1,08 | −0,24 | 1,36 | 0,83 |
| 2b | 1D | 27,3 % | 6,5 % | −28,7 % | −34,3 % | 0,95 | 0,19 | 1,37 | 1,10 |
| 3 | 1H | 47,7 % | −8,9 % | −22,1 % | −56,5 % | 2,16 | −0,17 | 1,66 | 0,86 |
| 3 | 4H | 29,0 % | −10,4 % | −26,9 % | −53,3 % | 1,08 | −0,20 | 1,36 | 0,84 |
| 3 | 1D | 27,3 % | −8,9 % | −28,7 % | −49,0 % | 0,95 | −0,18 | 1,37 | 0,84 |

El resto de pruebas y medidas, con los percentiles 50 y 95 del azar, están en [`resumen_aleatorio.csv`](resumen_aleatorio.csv).

## Percentil del Calmar en los otros tramos (solo descriptivo)

| Prueba | TRAIN 1H / 4H / 1D | VAL 1H / 4H / 1D | FULL 1H / 4H / 1D |
|---|---|---|---|
| 1a Entrada LONG | 99 / 99 / 96 | 62 / 85 / 78 | 99 / 96 / 90 |
| 1b Entrada SHORT | 100 / 100 / 92 | 91 / 84 / 92 | 100 / 96 / 99 |
| 1c Entradas | 100 / 100 / 100 | 93 / 92 / 95 | 100 / 100 / 100 |
| 4a LONG en filtro | 94 / 73 / 15 | 71 / 72 / 60 | 93 / 61 / 46 |
| 4b SHORT en filtro | 100 / 98 / 47 | 50 / 60 / 91 | 99 / 82 / 90 |
| 4c Ambas en filtro | 100 / 98 / 56 | 84 / 87 / 94 | 100 / 96 / 89 |
| 2a Salida LONG | 90 / 91 / 68 | 71 / 74 / 94 | 98 / 96 / 93 |
| 2b Salida SHORT | 99 / 97 / 83 | 59 / 81 / 75 | 100 / 100 / 92 |
| 2c Salidas | 99 / 97 / 72 | 69 / 86 / 95 | 100 / 100 / 96 |
| 3 Todo al azar | 100 / 100 / 100 | 97 / 97 / 98 | 100 / 100 / 100 |

Con todo el periodo (FULL) casi todo parece "ganador", pero esa cifra mezcla el tramo donde se ajustó la estrategia. Por eso el criterio se fijó en OOS. La entrada LONG pasa de 99 en TRAIN a 62-85 en VAL y 40-82 en OOS. Ese es el patrón de una pieza que se ajustó bien al pasado.

## Método

- **Motor:** el de VW1 (`backtest_vw1/eng_vw.joint`), copiado en [`eng_rand.py`](eng_rand.py) con un único añadido: la salida por tiempo opcional. Antes de cada temporalidad se comprueba que, con las señales y salidas reales, el motor nuevo da **exactamente** la misma curva y las mismas operaciones que el validado.
- **Costes:** 0,06 % de comisión + 0,06 % de slippage por lado, sin funding, los mismos en real y en azar. Son los de tu TradingView, así que las cifras de VW1 real difieren algo de las del informe original (0,08 % + 0).
- **Reglas que se mantienen:** riesgos (LONG 5 %; SHORT 1H 6 % / 4H 4 % / 1D 5 %), apalancamiento máximo 2x, una posición a la vez sin inversión, entrada en la apertura siguiente a la señal.
- **Entrada al azar:** cada barra tiene una probabilidad fija de dar señal, sin mirar el precio. Esa probabilidad se calibra por lado y temporalidad para que el número medio de operaciones iguale al de VW1 real: 1H 141 LONG / 130 SHORT; 4H 126 / 200; 1D 101 / 118. La calibración se comprueba en [`calibracion_aleatorio.csv`](calibracion_aleatorio.csv). La dirección no cambia, y el stop y el tamaño se calculan igual.
- **Salida al azar:** sin stop, trailing ni objetivo. Se sale en la apertura tras N barras, con N sacado de las duraciones reales de las operaciones de ese lado. El tamaño de la posición no cambia.
- **Filtro (pruebas 4):** LONG = cierre > EMA 800 h y BTC > EMA 800 h. SHORT = cierre < EMA 600 (en barras de 4h) más el filtro de volatilidad y, en 1H, el de extensión. Son exactamente las condiciones de VW1 sin la ruptura ni el pullback.
- **Simulaciones:** 1.000 por prueba y temporalidad, con semillas fijas, así que el resultado es reproducible. 30.000 simulaciones en total, unos 75 segundos.

## Límites

- **El tramo OOS no es virgen:** ya se había mirado en estudios anteriores. Aquí no se eligió nada con él, pero no es una prueba a ciegas.
- **Las pruebas se reparten en solo 3 temporalidades,** que además no son independientes (mismo activo y mismas fechas). Que una pieza quede en 80 o en 96 en una temporalidad concreta puede ser casualidad. Lo fiable es el patrón: salida y sistema completo, claramente mejor que el azar; entrada LONG, no.
- **El azar cambia algo más que lo que se prueba:**
  - Con entradas LONG al azar, el LONG ocupa la cuenta en otros momentos y bloquea más señales SHORT. En 1H y 4H, el SHORT pasa de 130 a 118 operaciones y de 200 a 177.
  - Con salidas al azar, al salir antes vuelve a entrar más veces. En 1H, el LONG pasa de 141 a 174 operaciones, con un 47 % del tiempo en mercado frente al 42 %.
- **"Salida al azar" quita también el stop de protección.** La prueba 2 mide el valor del stop y del trailing juntos, no solo el momento de salir.
- **Mismas limitaciones de datos que VW1:** solo ETH, de 2017-08 a 2026-10, sin funding.

## Archivos

| Archivo | Qué es |
|---|---|
| [`prereg_aleatorio.txt`](prereg_aleatorio.txt) | Pre-registro (pruebas, tramos y criterio, escrito antes de ejecutar) |
| [`pruebas_aleatorias.py`](pruebas_aleatorias.py) | Script principal. Uso: `python pruebas_aleatorias.py [n_sim]` (por defecto 1000). Requiere `numba pandas numpy scipy` |
| [`eng_rand.py`](eng_rand.py) | Motor de VW1 con salida por tiempo opcional |
| [`grafico.py`](grafico.py) → [`grafico_aleatorio_OOS.png`](grafico_aleatorio_OOS.png) | Gráfico del tramo OOS |
| [`resumen_aleatorio.csv`](resumen_aleatorio.csv) | Por prueba, temporalidad y tramo: valor real, mediana y percentil 95 del azar, y percentil de VW1, para Calmar, rentabilidad anual, caída y factor de beneficio |
| `simulaciones_aleatorio.csv.gz` | Las 30.000 simulaciones, una fila por simulación y tramo |
| [`calibracion_aleatorio.csv`](calibracion_aleatorio.csv) | Probabilidad por barra usada y operaciones medias obtenidas |
| [`real_VW1_costes_tv.csv`](real_VW1_costes_tv.csv) | VW1 real con estos costes, por tramo |
| [`log_ejecucion.txt`](log_ejecucion.txt) | Salida de la ejecución de 1.000 simulaciones |
