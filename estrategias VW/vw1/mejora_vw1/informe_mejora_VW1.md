# VW1: dónde falla y qué se puede cambiar

Fecha: 2026-12-04. Datos ETH y BTC hasta 2026-11-30. Costes 0,06 % de comisión + 0,06 % de slippage por lado. Pre-registro: [`prereg_mejora.txt`](prereg_mejora.txt). Lo escribí después del diagnóstico y antes de probar ninguna modificación, y lo subí en un commit aparte antes de ejecutar.

## Conclusión

1. **Dónde falla:**
   - **Los cortos en rebotes de mercados bajistas.** En 2022-23 son la mayor parte de las caídas.
   - **Los cortos de 4H en 2025-2026.** Solo aciertan el 21-28 % de las veces.
   - **Los largos de 1D en 2026.** Año negativo, −12 %, con ETH cayendo un 44 %.
   - **Los largos que compran con el precio ya muy estirado** sobre su media de 800 h. Rinden casi cero, antes y después de 2024.
2. **No propongo cambiar la lógica de VW1.** Todas las reglas que apuntan a esos fallos ya se probaron en estudios anteriores y se descartaron:
   - **Filtro de extensión en el largo (V9):** falla en BTC y DOGE, y en 2015-17 las grandes subidas empezaron precisamente "estiradas".
   - **En los cortos (W11, W12 y el estudio del 30-11):** filtros de régimen, enfriamiento tras pérdida, stops distintos, salida si la ruptura falla.

   Volver a probarlas con los mismos datos sería buscar hasta que algo salga bien por casualidad. No lo he hecho.
3. **Lo que sí se puede cambiar es cómo se opera, y una opción pasa el criterio: operar VW1 en 1H, 4H y 1D a la vez, con 1/3 del capital en cada una (M1).**
   - En los tres tramos tiene mejor rentabilidad/caída que la media de las tres temporalidades sueltas, y menos caída.
   - Con costes dobles también cumple.
   - Ningún año es negativo (1D solo tuvo −12 % en 2026).
   - El motivo: 1D apenas se mueve con 1H y 4H (correlación diaria 0,02 y 0,12).
4. **Pero M1 no supera a 1H sola.** En 2024 → 2026-10, 1H tiene Calmar 2,17 frente a 1,57 de la cartera. 1H es la mejor temporalidad en casi todos los tramos. Elegirla porque salió la mejor es justo el sesgo que conviene evitar, aunque sea una opción defendible:
   - Si quieres **menos dependencia de una sola temporalidad**: M1.
   - Si ya operas 1H y aceptas ese riesgo: quédate como estás.
5. **Añadir BTC (M2) no mejora:**
   - VW1 en BTC gana dinero en todos los tramos, pero bastante menos que en ETH.
   - Fuera de muestra, la cartera ETH + BTC empeora la rentabilidad/caída de ETH sola en las tres temporalidades.
   - **Rechazada,** y con ella la cartera completa (M3).

![Equity 2024-2026 por temporalidad y cartera](grafico_mejora.png)

## 1. Diagnóstico: dónde falla

Script: [`diagnostico.py`](diagnostico.py). CSV: `diag_anual.csv`, `diag_caidas.csv`, `diag_operaciones.csv`.

### Por año (rentabilidad de VW1; aporte de largos / cortos en log-retorno)

| Año | ETH | 1H | 4H | 1D | Lo destacable |
|---|---:|---:|---:|---:|---|
| 2018 | −82 % | +84 % | +109 % | +83 % | Lo ganan los cortos |
| 2019 | −2 % | +162 % | +116 % | +39 % | |
| 2020 | +470 % | +112 % | +81 % | +77 % | Lo ganan los largos; cortos ≈ 0 |
| 2021 | +399 % | +84 % | +71 % | +43 % | Cortos ligeramente negativos en 4H/1D |
| 2022 | −68 % | +37 % | +28 % | +41 % | Mercado bajista con rebotes: caídas del 22-25 % |
| 2023 | +91 % | +33 % | +42 % | +47 % | |
| 2024 | +46 % | +91 % | +59 % | +76 % | |
| 2025 | −11 % | +22 % | **+9 %** | +18 % | Cortos 4H: −0,12 de log-retorno, aciertan el 21 % |
| 2026 (hasta 30-11) | −45 % | +42 % | +15 % | **−12 %** | Largos 1D: −0,15, aciertan el 25 %. Cortos 4H aciertan el 28 % |

### Las peores caídas

| TF | Caída | Desde → hasta | Qué la causó (log-retorno largos / cortos) |
|---|---:|---|---|
| 1H | −25,8 % | 2023-04 → 2023-08 | −0,12 / −0,11 (los dos) |
| 1H | −24,8 % | 2022-08 → 2023-01 | −0,03 / **−0,16** (cortos en rebotes) |
| 4H | −26,9 % | 2024-12 → 2025-02 | −0,09 / −0,13 |
| 4H | −25,1 % | 2026-02 → 2026-05 | −0,05 / **−0,15** |
| 4H | −24,4 % | 2022-10 → 2023-01 | +0,04 / **−0,17** |
| 1D | −28,7 % | 2025-08 → 2026-05 (sin recuperar) | −0,14 / −0,10 |

En 7 de los 8 peores episodios de 1H y 4H, los cortos pierden más que los largos.

### Por tipo de operación (antes de 2024 / desde 2024)

- **Largos:** el tercio de compras con el precio más alejado de la EMA 800 h (más de unos 5 ATR) da un retorno medio de −0,9 % a +0,6 % por operación. El tercio más cercano da +0,8 % a +3,8 %. Pasa en las tres temporalidades y en los dos periodos. Lo mismo ocurre con las compras hechas mucho tiempo después de cruzar la media.
- **De dónde viene el beneficio del largo:** casi todo, de las operaciones que llegan al objetivo de +20 ATR (38 de 369 operaciones). Las que salen por stop suman ≈ 0. Pocas operaciones que iban ganando un 10 % acaban perdiendo (2-5 %): **la salida del largo no está fallando**.
- **Cortos:** ninguna característica medida (impulso de 60 días, volatilidad, extensión, tiempo en régimen) separa las buenas de las malas a la vez antes y después de 2024.

Esto encaja con la prueba contra el azar ([`../aleatorio_vw1/`](../aleatorio_vw1/informe_aleatorio_VW1.md)): la ruptura del largo compra tarde, cuando el precio ya está estirado, y por eso no gana a comprar al azar dentro del filtro.

## 2. Por qué no toco la lógica

El fallo más claro (largos estirados) tiene una regla obvia: no comprar si el precio está a más de X ATR de la media. **Ya se probó en V9** con X = 6 y 8, y también reduciendo el tamaño a la mitad:
- En 1D casi pasó en ETH, pero empeoró en BTC.
- En 1H y 4H empeoró en BTC y DOGE.
- En 2015-17 costaba −6,3 puntos de Calmar, porque las grandes tendencias empiezan con el precio muy estirado.

Repetirla ahora con otro umbral sería ajustar al mismo ETH de siempre. Lo mismo pasa con los cortos: W12 y el estudio de 2026-11-30 probaron más de 30 ideas sin mejora robusta. La lista completa de lo descartado está en el pre-registro, apartado 2.

## 3. Modificaciones probadas (sin parámetros nuevos)

Script: [`mejora.py`](mejora.py). Cada cuenta es VW1 sin ningún cambio. "Cartera" = cuentas separadas con el capital repartido a partes iguales al inicio de cada tramo, sin reequilibrar.

### Resultados (rentabilidad anual / caída máxima / Calmar)

| | TRAIN 2017-21 | VAL 2022-23 | **OOS 2024 → 2026-10** | Todo 2017 → 2026-11 |
|---|---|---|---|---|
| ETH 1H | 103 % / −17,2 % / 5,95 | 35 % / −25,8 % / 1,36 | **48 % / −22,1 % / 2,17** | 69 % / −25,8 % / 2,68 |
| ETH 4H | 83 % / −15,1 % / 5,50 | 35 % / −24,4 % / 1,43 | 29 % / −26,9 % / 1,08 | 53 % / −26,9 % / 1,96 |
| ETH 1D | 59 % / −19,7 % / 3,02 | 44 % / −22,0 % / 2,01 | 28 % / −28,7 % / 0,96 | 44 % / −28,7 % / 1,53 |
| **M1: ETH 1H + 4H + 1D** | 85 % / **−13,2 %** / **6,39** | 38 % / −20,9 % / 1,83 | 35 % / −22,5 % / **1,57** | 58 % / −22,6 % / 2,57 |
| BTC 1H | 67 % / −27,7 % / 2,40 | 44 % / −21,8 % / 2,02 | 18 % / −30,3 % / 0,60 | 46 % / −30,3 % / 1,50 |
| BTC 4H | 85 % / −26,4 % / 3,23 | 11 % / −38,8 % / 0,27 | 19 % / −28,0 % / 0,68 | 47 % / −38,8 % / 1,21 |
| BTC 1D | 26 % / −32,0 % / 0,80 | 69 % / −18,8 % / 3,65 | 15 % / −44,2 % / 0,35 | 29 % / −44,2 % / 0,65 |
| M2: ETH + BTC 1H | 87 % / −14,9 % / 5,86 | 40 % / −19,7 % / 2,01 | 35 % / −22,9 % / 1,51 | 61 % / −21,7 % / 2,81 |
| M2: ETH + BTC 4H | 84 % / −19,6 % / 4,29 | 23 % / −24,9 % / 0,94 | 24 % / −21,6 % / 1,12 | 50 % / −25,2 % / 1,98 |
| M2: ETH + BTC 1D | 46 % / −15,4 % / 2,98 | 57 % / −16,4 % / 3,47 | 22 % / −34,8 % / 0,62 | 38 % / −32,4 % / 1,17 |
| M3: ETH y BTC × 3 TF | 76 % / −16,5 % / 4,58 | 41 % / −17,8 % / 2,28 | 27 % / −21,2 % / 1,27 | 52 % / −20,7 % / 2,51 |

DOGE, solo como descripción (2019-07 → 2026-10): gana en VAL y OOS en 1H y 4H. En 1D pierde en VAL (−7 % anual).

### Criterio pre-registrado

| Prueba | Resultado | Detalle |
|---|---|---|
| **M1** cartera de temporalidades | **Se acepta** | Calmar de la cartera frente a la media de las tres: TRAIN 6,39 vs 4,82; VAL 1,83 vs 1,60; OOS 1,57 vs 1,40. Caída: −13,2 vs −17,3 %; −20,9 vs −24,1 %; −22,5 vs −25,9 %. Con costes ×2 en OOS: 1,02 vs 0,95 y −25,7 vs −28,5 %. |
| **M2** añadir BTC | **Se rechaza** | (a) BTC gana en los tres tramos en las 3 temporalidades. (b) Pero ETH + BTC mejora a ETH sola en OOS solo en 4H (1,12 vs 1,08), y en 4H no mejora ni TRAIN ni VAL. 0 de 3 temporalidades cumplen. |
| **M3** cartera completa | No se recomienda | Requería M1 y M2. |

### Por año

Medido sobre una rejilla horaria al cierre de cada vela. Puede diferir 1-3 puntos de la tabla del apartado 1 cuando una vela de 1D cruza el fin de año.

| Año | ETH 1H | ETH 4H | ETH 1D | **M1** |
|---|---:|---:|---:|---:|
| 2018 | +84 % | +109 % | +83 % | +92 % |
| 2019 | +162 % | +116 % | +39 % | +106 % |
| 2020 | +113 % | +82 % | +79 % | +91 % |
| 2021 | +84 % | +71 % | +46 % | +67 % |
| 2022 | +37 % | +27 % | +40 % | +35 % |
| 2023 | +33 % | +43 % | +48 % | +41 % |
| 2024 | +91 % | +59 % | +76 % | +75 % |
| 2025 | +22 % | +9 % | +18 % | +16 % |
| 2026 (hasta 30-11) | +42 % | +15 % | −12 % | +15 % |

Correlación de los retornos diarios: 1H-4H 0,67; 1H-1D 0,02; 4H-1D 0,12. La cartera funciona porque 1D va casi por libre, aunque 1D sola es la más floja de las tres.

## 4. Qué haría con esto

- **Si quieres cambiar algo:** pon VW1 en tres gráficos de TradingView (ETH 1H, 4H y 1D), cada uno con un tercio del capital. No hay que tocar el Pine.
  - Qué esperar: menos rentabilidad que 1H sola y más que 4H o 1D, con caídas algo menores y sin depender de que una temporalidad concreta siga funcionando.
  - Con costes ×2, la ventaja se mantiene.
  - Aviso: VW1 usa riesgo por operación sobre el capital de la cuenta. Con tres cuentas, cada una arriesga ese % sobre su tercio. El riesgo total es el mismo que con una cuenta, no el triple.
- **Si ya operas solo 1H:** los datos no dicen que la cartera sea mejor que 1H, solo más robusta. Es decisión tuya.
- **Siguiente revisión de la lógica:** cuando haya 6-12 meses de datos nuevos (los de octubre y noviembre de 2026 solo tienen 2-5 operaciones por temporalidad). Con datos realmente nuevos se podría volver a mirar si el patrón de "largos estirados" se mantiene, sin depender del ETH ya usado.

## Límites

- El tramo OOS (2024 → 2026-10) ya se había mirado en estudios anteriores. M1 y M2 no tienen parámetros que ajustar, así que el riesgo de sobreajuste es bajo, pero no es una prueba a ciegas.
- Una cartera casi siempre reduce la caída frente a la media de sus partes. M1 era probable que pasara, y lo que aporta el estudio es **cuánto**.
- Las 3 temporalidades son el mismo activo. En un crash fuerte pueden caer a la vez: la peor caída de OOS de la cartera (−22,5 %) es casi igual que la de 1H sola (−22,1 %).
- Sin funding. Datos de 2026 de Twelve Data (otro proveedor que Binance). 1D tiene la sensibilidad a la hora de cierre de la vela documentada en V10.

## Archivos

| Archivo | Qué es |
|---|---|
| [`prereg_mejora.txt`](prereg_mejora.txt) | Pre-registro: diagnóstico resumido, lo descartado, modificaciones y criterio |
| [`comun.py`](comun.py) | Datos (originales + Twelve Data hasta 2026-11-30), costes, tramos, métricas |
| [`diagnostico.py`](diagnostico.py) | Diagnóstico → `diag_anual.csv`, `diag_caidas.csv`, `diag_operaciones.csv` |
| [`mejora.py`](mejora.py) | M1-M3 → `resultados_mejora.csv`, `criterio_mejora.csv`, `anual_mejora.csv`, `correlacion_diaria.csv` |
| [`grafico_mejora.py`](grafico_mejora.py) → [`grafico_mejora.png`](grafico_mejora.png) | Equity 2024-2026 |

Uso: `pip install numba pandas numpy scipy matplotlib`, luego `python diagnostico.py && python mejora.py && python grafico_mejora.py` desde esta carpeta. Tarda menos de un minuto.
