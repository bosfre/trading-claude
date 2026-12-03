# trading-claude — guía para Claude Code

Investigación de estrategias de trading sobre **ETHUSDT** (perpetuo, Binance) con backtests en Python y Pine Script v6 para TradingView. Todo en español: código comentado, informes y commits.

## Estado actual (lee esto primero)

| Serie | Vigente | Lógica en una línea | Dónde |
|---|---|---|---|
| LONG (V) | **V10** (= V8 = V9 = V11 en lógica) | Ruptura Donchian 140 h + EMA 800 h + BTC > EMA 800 h; stop/trailing 5 ATR (ATR 56 h), TP 20 ATR, riesgo 5 %, apalancamiento máx. 2x. Periodos en horas → igual en 1H/4H/1D | `estrategia long/v10/` |
| SHORT (W) | **W11** (W10 dentro de VW1) | Régimen close < EMA 600 (barras 4h) + ruptura de mínimos o pullback fallido + filtro de volatilidad + stop Chandelier. W11 = stop por tipo de entrada (ruptura 0,70×) y 1H sin toma parcial. **W12 no existe como estrategia**: dos estudios sin mejora | `estrategia short/w10/`, `w11/`, `w12/` |
| LONG+SHORT | **VW1** = V10 + W10, una sola posición, sin inversión | Motor conjunto validado (reproduce V10 y W10 exactos). Pruebas de estrés y de TP fijo hechas: no se cambia nada | `estrategias VW/vw1/` |

Hallazgos que condicionan el trabajo siguiente:
- **W11 no confirma su ventaja sobre W10 en 2026** (HOLDOUT26, 27–37 operaciones, no concluyente): queda por debajo en las tres temporalidades. Su mejora solo está demostrada en el periodo de diseño. Ver `estrategia short/w12/W12_resultados.md`.
- En 2026 los cortos pierden en 1D y apenas ganan en 4H; 1H aguanta.
- VW1 con ejecución manual y costes realistas: la ventaja depende de pocas operaciones grandes; con el escenario severo casi desaparece en 2024-26 (`estrategias VW/vw1/informe_VW1_estres.md`).

Pendiente:
- Compilar VW1 en TradingView y comparar con el apartado 8 de `informe_VW1_backtest.md`.
- Alinear los Pine (W9–W11, VW1) con los costes confirmados del usuario y revisar `margin_short` (ver `estrategia short/ENCARGO_CODEX.md`).
- Decidir VW2 (SHORT → W11) con el motor conjunto, teniendo en cuenta el resultado de 2026.
- Investigar por qué el Calmar de OOS1 no mejora en 4H y 1D.

## Entorno y comandos

- Python en `.venv/` (Windows). Instalar: `python -m venv .venv` y `.venv/Scripts/python -m pip install -r requirements.txt`.
- Ejecutar siempre con `.venv/Scripts/python` (el Python del sistema no tiene numba).
- Los scripts calculan la raíz del repo desde su propia ubicación: se pueden lanzar desde cualquier carpeta, pero lo habitual es `cd` a la carpeta del backtest.
- **Prueba de humo** (≈5 s, debe dar diferencia 0 / ~1e-15): `cd "estrategias VW/vw1/backtest_vw1" && ../../../.venv/Scripts/python validate_vw1.py`. Ejecútala tras tocar cualquier motor o carga de datos.
- VW1 completo: `validate_vw1.py` → `run_vw1.py` → `criterios_vw1.py` → `mk_informe_vw1.py`.

## Datos

- `csvs/` — Binance, columnas `timestamp,open,high,low,close,volume`, 2017-08-17 → 2026-01-06 (ETH, BTC, DOGE, ETC en 15m/1h/4h/1d según el par). Los `*-2026-01-xx.csv` son descargas anteriores; los backtests usan `ETHUSDT_1h.csv` etc.
- `csvs/ext2026/` — ETH/USD 2026-01-06 → noviembre de 2026 (Twelve Data 1H/4H, Alpha Vantage 1D). Lo usa `estrategia short/w12/` (`load(d, ext=True)`).
- Tramo 2026-01 → 2026-10-03 de Twelve Data usado por V10 y VW1: `estrategia long/v9/backtest_v9/datos_nuevos/` (sin volumen). Lo carga `data8.py`.
- Los resultados 1D cambian mucho según el proveedor de datos (Binance frente a Alpha Vantage): dilo al comparar.
- Holdouts extra usados por V10: ETH 2015-08 → 2017-08 (FMP, solo 1D), ETC completo.
- No sobrescribas los CSV de `csvs/`: si añades datos, archivo nuevo y anótalo en el README.

## Protocolo de investigación (obligatorio)

Es la parte que da valor al repo. Cualquier versión nueva (Vn, Wn, VWn) sigue esto:

1. **Tramos fijos:** TRAIN 2017-08-17 → 2021-12-31 · VAL 2022-2023 · OOS1 2024-01 → 2026-01-10 · OOS2 / HOLDOUT26 2026-01 → nov-2026. Los tramos se miden sobre **una curva de equity continua**, no reiniciando. 2026 ya se ha mirado (W12, estrés y stops de VW1): para variantes nuevas no es un test virgen, y hay que decirlo.
2. **Pre-registro antes de ejecutar:** `vN_prereg.txt` con hipótesis, variantes exactas, criterio de aceptación y holdouts. Fechado. Cambios posteriores solo como «ENMIENDA n», escrita antes de la ronda siguiente.
3. **Elegir solo con TRAIN/VAL/DEV (≤ 2023-12-31).** OOS se abre únicamente para candidatas que ya pasaron, y cada acceso se apunta en `oos_access_log.txt` (fecha, qué se miró, para qué). Para el LONG no queda OOS virgen; dilo en los informes.
4. **Contra falsos positivos:** una palanca se adopta si pasa en ≥ 2 de 3 temporalidades con el mismo signo y parámetros, o en 1 con efecto grande y un vecino de parámetros que también pase. Un punto aislado es ruido. Nunca aceptar algo que empeore 1D.
5. **Holdouts / robustez:** costes ×2 (y ×3), BTC y DOGE, ETC, retorno por año, a igual DD.
6. **Resultado nulo = se documenta.** Si nada pasa, la versión nueva es igual a la anterior en lógica (como V9 y V11). No forzar mejoras.
7. **Reducir riesgo por operación no es edge:** se presenta aparte, como frontera rentabilidad/DD.
8. Antes de medir algo nuevo, **validar el motor** reproduciendo la versión anterior (igualdad exacta de equity).

Lista de ideas ya descartadas en el LONG (no repetir sin motivo nuevo): ver cabecera de `estrategia long/v10/backtest_v10/v10_prereg.txt` y `informe_V11.md` (macro Nasdaq/DXY, funding).

## Costes y convenciones de métricas

- **Costes reales confirmados del usuario (TradingView/exchange): comisión 0,06 % + slippage 0,06 % por lado.** Es el modelo de `estrategia short/tv_match/` y `w12/`, y el que debe usar cualquier trabajo nuevo.
- Modelos históricos (no comparables entre sí sin decirlo): LONG motor V10 0,06 % + slippage por activo + funding; SHORT W8–W11 0,05 % + 0,03 %; Pine VW1 y W9–W11 0,08 % y slippage 0.
- Métricas habituales: rentabilidad total, CAGR, DD máximo, **Calmar (CAGR/|DD|) como métrica principal**, PF, acierto, nº de operaciones, R/operación.
- Python y TradingView no coinciden exactamente (datos, emulador, anclaje de vela 1D). Comparar por rangos y documentar diferencias.
- **TradingView del usuario (plan gratuito):** 1D con historial completo; 4H y 1H con 2.500 velas máximo (con 1H las EMA de régimen de ~2.400 velas dejan los cortos sin operar); no exporta la lista de operaciones, así que no se compara operación a operación.

## Estructura y estilo

- Una carpeta por versión: `informe_VN.md` (veredicto primero, luego tablas), CSV de resultados, `.pine` si cambió la lógica, `backtest_vN/` con el código y su `LEEME.md`. Actualiza el índice (`estrategia long/README.md`, `estrategias VW/README.md` o el README raíz).
- **No aplanar carpetas anidadas** (`backtest_v6/backtest_v6/`…): hay scripts que calculan la raíz con `HERE/../../..`. Algunos scripts LONG antiguos tienen rutas absolutas de sesiones previas (`/home/claude/...`, `/mnt/user-data/uploads`): ajústalas antes de ejecutarlos.
- **No modificar el código de versiones cerradas**: las nuevas lo importan por ruta (como `prep_vw.py` importa `v10/backtest_v10` y `w11/backtest_w11.py`) o lo copian a su carpeta.
- Los `.pkl` y `trials*.jsonl` son salidas de ejecución; pueden regenerarse.
- Pine Script v6, `strategy()` con los costes declarados, inputs agrupados y con valores por defecto = los del backtest, panel de diagnóstico. No hay compilador de Pine aquí: marca siempre como «no verificado en TradingView» lo que no se haya compilado.

## Límites

- Es investigación y backtesting, no ejecución real. No conectar brokers ni enviar órdenes desde este repo sin que el usuario lo pida explícitamente.
- Informes honestos: lo no verificado se dice; no presentar como criterio superado un análisis que no estaba en el pre-registro.
