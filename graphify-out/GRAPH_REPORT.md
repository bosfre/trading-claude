# Graph Report - trading-claude  (2026-12-03)

## Corpus Check
- 209 files · ~132,274 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 127 file(s) not represented in the graph (top: .csv 104, .pine 14, (none) 4)
- WARNING: 127 of 336 files seen (38%) have no supported extractor and are missing from this graph entirely. It may look complete while representing only part of the codebase.

## Summary
- 1198 nodes · 2922 edges · 77 communities (68 shown, 9 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 93 edges (avg confidence: 0.86)
- Token cost: 368,203 input · 0 output

## Community Hubs (Navigation)
- V6 backtest y búsqueda
- V10 comparativas V9
- V10 experimentos y ensamble
- V10 carga de datos
- V9 rejilla exp8
- V10 rejilla exp8
- V11 filtros macro (rechazados)
- Generadores de informes V7-V10
- W12 estudio común y control
- Riesgo, costes y paridad TV (largos)
- Lógica LONG vigente (Donchian+EMA+ATR)
- W8-W10 lógica y resultados SHORT
- VW1 datos y señales (prep_vw)
- V7 experimentos
- V9 carga de datos
- V8 rejilla exp8
- V8 carga de datos
- V10 motor base y diagnóstico
- W4 backtest
- V7 motor eng7
- V7 laboratorio y diagnóstico
- Encargo Codex W12 y auditoría
- Fuentes de datos y TradingView
- V9 experimentos exp9
- VW1 pruebas de estrés
- W12 motor backtest
- Informe cortos y stops (W12)
- VW1 veredicto y serie VW
- V10 generador de informe
- V7 motor base
- V8 motor base
- V9 motor base
- Señales v3-v5 y tv_match
- VW1 pre-registro C1-C5
- Motor V8 y stops W12
- V8 emulador Pine
- V7 núcleo de evaluación
- V10 panel y comparación V7
- W12 datos extendidos y rejilla
- VW1 motor conjunto
- V8 generador de señales
- Hold-out H7 y anuales
- Metodología: tramos y pre-registro
- Serie SHORT: índice y costes
- W11 backtest
- V8 rondas y H7
- V10 emulador Pine
- V9 emulador Pine
- V9 puertas de aceptación
- W11 entradas y stops
- W12 indicadores
- W1 backtest inicial
- VW1 estrés: escenarios
- V9 emulación TradingView
- V10 sensibilidad al ancla 1D
- V9 comparativas
- VW1 generador de informe
- VW1 motor con TP fijo
- V10 motor eng10
- W11 datos e indicadores
- V8 motor eng7
- V9 comparación a igual DD
- W6 resultados
- V10 motor eng8
- V8 motor eng8
- V8 emulación TV final
- V10 señales v3-v5
- V7 carga CSV
- V8 carga CSV
- V8 señales v3-v5
- V9 carga CSV
- V9 señales v3-v5
- VW1 evaluación de criterios
- Hold-out 2026 y hallazgos
- VW1 estrés: tablas
- V8 exportación

## God Nodes (most connected - your core abstractions)
1. `Informe V10` - 35 edges
2. `Informe V7` - 35 edges
3. `Informe VW1 backtest` - 26 edges
4. `Estrategia LONG — índice por versiones` - 25 edges
5. `README backtest V6` - 24 edges
6. `Informe V9` - 23 edges
7. `W10 (W9 + percentil de volatilidad por temporalidad)` - 23 edges
8. `Informe V11` - 22 edges
9. `LEEME backtest_v10` - 21 edges
10. `Informe V8` - 20 edges

## Surprising Connections (you probably didn't know these)
- `Stop dinámico trailing (solo se mueve a favor)` --semantically_similar_to--> `Stop Chandelier (mult × ATR equivalente 4h, trailing)`  [INFERRED] [semantically similar]
  estrategias VW/vw1/stops_tp/informe_stops_TP.md → estrategia short/w8/W8_resultados.md
- `C4 Costes (×2, ×3: Calmar > 1)` --semantically_similar_to--> `Estrés de costes ×1/×2/×3 y slippage ×4`  [INFERRED] [semantically similar]
  estrategias VW/vw1/backtest_vw1/vw1_prereg.txt → estrategia short/w8/W8_resultados.md
- `Take profit fijo (3–50 % y 1R–8R) como orden límite` --semantically_similar_to--> `Toma parcial 25 % a 1,5 ATR (1H)`  [INFERRED] [semantically similar]
  estrategias VW/vw1/stops_tp/informe_stops_TP.md → estrategia short/w9/W9_resultados.md
- `Parámetros movidos ±20 % (300 combinaciones)` --semantically_similar_to--> `Vecindario de 81 variantes (W10 vs W9)`  [INFERRED] [semantically similar]
  estrategias VW/vw1/informe_VW1_estres.md → estrategia short/w10/W10_resultados.md
- `Modelo de costes 'pine' (0,08 %, slippage 0, sin funding)` --semantically_similar_to--> `Coste Pine: comisión 0,08 % por ejecución, slippage 0`  [INFERRED] [semantically similar]
  estrategias VW/vw1/backtest_vw1/vw1_prereg.txt → estrategia short/w11/auditoria_Pine_motor_W10_W11.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Lógica LONG vigente: Donchian 140 h + EMA 800 h + filtro BTC + trailing 5 ATR + TP 20 ATR + riesgo 5 %** — estrategia_long_readme_ruptura_donchian_140h, estrategia_long_readme_filtro_regimen_ema_800h, estrategia_long_v8_informe_v8_filtro_regimen_btc, estrategia_long_readme_stop_trailing_5_atr, estrategia_long_readme_take_profit_20_atr, estrategia_long_readme_riesgo_5pct_apalancamiento_2x [EXTRACTED 1.00]
- **Protocolo de validación: tramos + pre-registro + criterio accept9 + R1-R3 + holdouts + registro OOS** — readme_tramos_train_val_oos, readme_criterios_preregistrados, estrategia_long_v9_informe_v9_criterio_accept9, estrategia_long_v10_backtest_v10_v10_prereg_reglas_r1_r3, estrategia_long_v10_backtest_v10_v10_prereg_holdouts_v10, estrategia_long_v6_backtest_v6_readme_registro_acceso_oos [INFERRED 0.85]
- **Pipeline de investigación V10 (motor, arnés, rondas, informe)** — estrategia_long_v10_backtest_v10_eng10, estrategia_long_v10_backtest_v10_exp10, estrategia_long_v10_backtest_v10_round10a, estrategia_long_v10_backtest_v10_round10b, estrategia_long_v10_backtest_v10_round10c, estrategia_long_v10_backtest_v10_mk_exp10, estrategia_long_v10_backtest_v10_mk_report10 [EXTRACTED 1.00]
- **Linaje de la serie SHORT W4→W5→W6→W8→W9→W10→W11** — estrategia_short_readme_w4, estrategia_short_w5_w5_resultados_w5, estrategia_short_w6_w6_resultados_w6, estrategia_short_w8_w8_resultados_w8, estrategia_short_w9_w9_resultados_w9, estrategia_short_w10_w10_resultados_w10, estrategia_short_w11_w11_resultados_w11 [INFERRED 0.85]
- **Criterios pre-registrados C1–C5 de VW1** — estrategias_vw_vw1_backtest_vw1_vw1_prereg_c1_solapamiento, estrategias_vw_vw1_backtest_vw1_vw1_prereg_c2_calidad, estrategias_vw_vw1_backtest_vw1_vw1_prereg_c3_consistencia, estrategias_vw_vw1_backtest_vw1_vw1_prereg_c4_costes, estrategias_vw_vw1_backtest_vw1_vw1_prereg_c5_drawdown, estrategias_vw_vw1_backtest_vw1_vw1_prereg_vw1_flip [EXTRACTED 1.00]
- **Protocolo de validación W12 (paridad, walk-forward, bootstrap, Holm, holdout)** — estrategia_short_w11_preregistro_w12_walk_forward_criterio_paridad, estrategia_short_w11_preregistro_w12_walk_forward_walk_forward_folds, estrategia_short_w11_preregistro_w12_walk_forward_bootstrap_bloques_14d, estrategia_short_w11_preregistro_w12_walk_forward_holm_bonferroni, estrategia_short_w11_preregistro_w12_walk_forward_metrica_cagr_dd, estrategia_short_encargo_codex_holdout26 [INFERRED 0.85]

## Communities (77 total, 9 thin omitted)

### Community 0 - "V6 backtest y búsqueda"
Cohesion: 0.06
Nodes (40): V6 — primer backtest validado en Python, conv(), evaluate(), obj(), load(), new_csv(), rd(), rs() (+32 more)

### Community 1 - "V10 comparativas V9"
Cohesion: 0.09
Nodes (27): daily(), met(), match(), wst(), match(), wst(), accept9(), base_res() (+19 more)

### Community 2 - "V10 experimentos y ensamble"
Cohesion: 0.11
Nodes (17): ensemble(), LEEME backtest_v10, Registro de accesos OOS V10, Pre-registro V10, Enmienda 1: G2b estancamiento con umbrales alcanzables, Enmienda 2: curva de sensibilidad del enfriamiento (C = 50–200 h), Enmienda 3: hipótesis G7 ensamble de anclas, Hipótesis V10 G1–G6 (volumen, estancamiento, enfriamiento, ruptura fallida, ancla trailing, 2 cierres) (+9 more)

### Community 3 - "V10 carga de datos"
Cohesion: 0.08
Nodes (17): _agg(), load8(), load_all(), load_etc(), load_series8(), Series8, Series8P, td_1h() (+9 more)

### Community 4 - "V9 rejilla exp8"
Cohesion: 0.10
Nodes (21): accept(), base_stats(), calm(), deltas(), eval_variant(), gen8(), log(), matched_dd() (+13 more)

### Community 5 - "V10 rejilla exp8"
Cohesion: 0.10
Nodes (20): accept(), base_stats(), calm(), deltas(), eval_variant(), gen8(), matched_dd(), ref_close() (+12 more)

### Community 6 - "V11 filtros macro (rechazados)"
Cohesion: 0.11
Nodes (13): V11 — filtros macro rechazados; lógica = V10, cond(), gen11(), macro_ok(), run11v(), Informe V11, Funding previo a la entrada sin relación con el resultado (p 0,12–0,93), Resultado V11: 0 de 21 pruebas pasan; todos los filtros empeoran VAL (+5 more)

### Community 7 - "Generadores de informes V7-V10"
Cohesion: 0.13
Nodes (23): es(), g(), tab_blend(), tab_boot(), tab_common(), tab_costs(), tab_eqdd(), tab_tv() (+15 more)

### Community 8 - "W12 estudio común y control"
Cohesion: 0.11
Nodes (5): df(), backtest(), met(), run(), tfobj()

### Community 9 - "Riesgo, costes y paridad TV (largos)"
Cohesion: 0.12
Nodes (24): Frontera de riesgo (riesgo → CAGR por DD objetivo), Reproducción de 27 operaciones de TradingView 1D (2015-10 → 2017-06), Modelo de costes del repo (comisión 6 pb, slippage por activo, funding 0,005 %/8 h), Comparación a igual drawdown (reescalado de riesgo), Informe V8, Emulador de la semántica de TradingView (engtv.py), Declaración margin_long = 50 en el Pine, OOS virgen 2026-01 → 2026-10 (Twelve Data) (+16 more)

### Community 10 - "Lógica LONG vigente (Donchian+EMA+ATR)"
Cohesion: 0.14
Nodes (17): Estrategia LONG — índice por versiones, Lógica vigente LONG (V8 = V9 = V10 = V11), Artefactos no recuperados (V5 Pine, informe V6, CSV extra V9, logs V11), V3 — primera versión Pine, V4 — segunda iteración, V7 — corrige TP del Pine, V8 — añade filtro BTC > EMA 800 h, V9 — 15 hipótesis rechazadas; lógica = V8 (+9 more)

### Community 11 - "W8-W10 lógica y resultados SHORT"
Cohesion: 0.17
Nodes (21): W10 resultados, Cartera 1D+4H+1H (1/3 por TF, λ = 1,5), Correlación de rangos IS→OOS (−0,44 en 1H = sobreajuste), Régimen EMA 600 (close < EMA, barras de 4h), Salida por cierre sobre la EMA de régimen (no incluida), Vecindario de 81 variantes (W10 vs W9), W10 (W9 + percentil de volatilidad por temporalidad), W8 resultados (+13 more)

### Community 12 - "VW1 datos y señales (prep_vw)"
Cohesion: 0.12
Nodes (7): backtest_vw1 LEEME, arrays(), blend(), seg_idx(), series(), stats(), boot()

### Community 13 - "V7 experimentos"
Cohesion: 0.13
Nodes (14): build(), calm(), delta_table(), ens_run(), eval_variant(), log_trial(), matched_dd(), metrics() (+6 more)

### Community 14 - "V9 carga de datos"
Cohesion: 0.14
Nodes (10): _agg(), load8(), load_all(), load_etc(), load_series8(), Series8, Series8P, td_1h() (+2 more)

### Community 15 - "V8 rejilla exp8"
Cohesion: 0.17
Nodes (13): accept(), base_stats(), calm(), deltas(), eval_variant(), gen8(), matched_dd(), ref_close() (+5 more)

### Community 16 - "V8 carga de datos"
Cohesion: 0.16
Nodes (8): _agg(), load8(), load_all(), load_etc(), load_series8(), Series8, Series8P, td_1h()

### Community 17 - "V10 motor base y diagnóstico"
Cohesion: 0.19
Nodes (9): adx_nb(), atr_nb(), ema_nb(), engine(), load_series(), rmax_prev(), rmin_prev(), Series (+1 more)

### Community 18 - "W4 backtest"
Cohesion: 0.19
Nodes (15): atr_rma(), backtest(), backtest4(), base(), bounds(), ema_f(), LLarr(), make() (+7 more)

### Community 19 - "V7 motor eng7"
Cohesion: 0.18
Nodes (7): engine7(), run7(), Registro de accesos OOS V7, Informe V7, Cortos selectivos (solo mercados bajistas profundos), Piramidación (+4 ATR, 25 %, 1 añadido), ~210 variantes descartadas (volatilidad, throttle DD, trinquetes, TP, N×L, multi-velocidad)

### Community 21 - "Encargo Codex W12 y auditoría"
Cohesion: 0.16
Nodes (17): Encargo para Codex (W12), Criterios de aceptación Codex (a)–(f) frente a W11, Hipótesis margin call de TradingView (1H W10 −21,6 %), Registro de pruebas trials.jsonl + oos_access_log, Búsqueda sistemática con walk-forward anclado, Auditoría Pine vs motor W10/W11, Coste Pine: comisión 0,08 % por ejecución, slippage 0, Margen/liquidación: margin_short=50 vs tope 2x del motor (+9 more)

### Community 22 - "Fuentes de datos y TradingView"
Cohesion: 0.17
Nodes (15): Límites TradingView plan gratuito (2.500 velas 4H/1H), Sensibilidad al vendor de datos, Fuentes de datos ETH, Alpha Vantage DIGITAL_CURRENCY_DAILY (ETH/USD diario desde 2015), Binance ETHUSDT CSV 2017-08-17 → 2026-01-06, CoinMarketCap (solo cotizaciones), FMP crypto/chart (sin probar), Serie híbrida 1D (Alpha Vantage + Binance + Alpha Vantage) (+7 more)

### Community 23 - "V9 experimentos exp9"
Cohesion: 0.18
Nodes (8): accept9(), base_res(), calm(), deltas9(), eval9(), log(), summ9(), trial9()

### Community 24 - "VW1 pruebas de estrés"
Cohesion: 0.16
Nodes (5): run(), estres_vw1 LEEME, met(), prep(), sim()

### Community 25 - "W12 motor backtest"
Cohesion: 0.17
Nodes (8): backtest(), bounds(), build_signal(), cli_costs(), marr_for(), run_cfg(), seg_metrics(), yearly()

### Community 26 - "Informe cortos y stops (W12)"
Cohesion: 0.20
Nodes (17): Informe cortos y stops, Conclusión: sin mejora robusta de cortos ni stop inicial; VW1 se queda, Diagnóstico de cortos W10 (62–68 % perdedoras rebotan tras la entrada), Subir el riesgo de los cortos = apalancamiento, no mejora, Stop inicial VW1 (largo −5 ATR, corto +3 ATR / 2 ATR en 1D), Pre-registro W12 (prereg.txt), Criterio: Calmar mejor en TRAIN y VAL en ≥2 de 3 TF, F1: solo cortos si BTC bajo su EMA 800 h (+9 more)

### Community 27 - "VW1 veredicto y serie VW"
Cohesion: 0.18
Nodes (17): estrategias VW README, Serie VW (LONG V + SHORT W en un solo Pine), Eficiencia de la combinación (82–95 % del producto de multiplicadores), Veredicto VW1: mejor Calmar FULL, ventaja concentrada en TRAIN, Veredicto estrés: 1H aguanta mejor; con escenario B la ventaja casi desaparece, VW1 LEEME, Filtro BTC > EMA 800 h, Interruptores Operar LONG / Operar SHORT (+9 more)

### Community 28 - "V10 generador de informe"
Cohesion: 0.29
Nodes (12): anc_rows(), cmp_rows(), cost_rows(), ens_rows(), _es(), front_rows(), nm(), pr() (+4 more)

### Community 29 - "V7 motor base"
Cohesion: 0.18
Nodes (10): adx_nb(), atr_nb(), ema_nb(), engine(), load_series(), rmax_prev(), rmin_prev(), Series (+2 more)

### Community 30 - "V8 motor base"
Cohesion: 0.25
Nodes (9): adx_nb(), atr_nb(), ema_nb(), engine(), load_series(), rmax_prev(), rmin_prev(), Series (+1 more)

### Community 31 - "V9 motor base"
Cohesion: 0.25
Nodes (9): adx_nb(), atr_nb(), ema_nb(), engine(), load_series(), rmax_prev(), rmin_prev(), Series (+1 more)

### Community 32 - "Señales v3-v5 y tv_match"
Cohesion: 0.25
Nodes (8): hb(), v3(), v4(), v5(), atr_rma(), backtest(), prep(), seg_metrics()

### Community 33 - "VW1 pre-registro C1-C5"
Cohesion: 0.25
Nodes (15): Funding de perpetuos (no modelado), VW1 pre-registro, C1 Solapamiento (< 20 % operaciones perdidas), C2 Calidad (Calmar FULL > A y B en ≥2/3 TF), C3 Consistencia (TRAIN, VAL, OOS1), C4 Costes (×2, ×3: Calmar > 1), C5 Drawdown (≤ +5 pp sobre el peor componente), Calmar (CAGR / DD máximo) (+7 more)

### Community 34 - "Motor V8 y stops W12"
Cohesion: 0.15
Nodes (5): engine8(), run8(), costs(), joint(), run()

### Community 35 - "V8 emulador Pine"
Cohesion: 0.26
Nodes (8): pine_atr(), pine_highest_prev(), pine_rma(), pine_signals(), run_tv(), tv_engine(), tv_stats(), go()

### Community 36 - "V7 núcleo de evaluación"
Cohesion: 0.19
Nodes (8): conv(), evaluate(), gen(), htf_ema(), run(), hb(), run_v(), trade_table()

### Community 37 - "V10 panel y comparación V7"
Cohesion: 0.19
Nodes (11): V10 — lógica V9 + panel diagnóstico + preset de riesgo, Eliminación de la piramidación experimental en el Pine V10, Cifras 1D del usuario (+366 %) ≈ V7 sin filtro BTC (+380 %), Panel de diagnóstico del filtro BTC (Pine V10), Preset de riesgo por TF (1H 3,3 % · 4H 4,2 % · 1D 3,0 %), V10_ETH_Donchian_EMA_ATR_TP_BTC.pine, Comparación TradingView 1D (V11), Cautela: tramo 2015-17 de muy baja liquidez (+3 more)

### Community 38 - "W12 datos extendidos y rejilla"
Cohesion: 0.16
Nodes (7): td(), W12 resultados, Enfriamiento tras pérdida (descartado), Filtro de lateralidad (ER de Kaufman), Filtro de pendiente de la EMA de régimen, Hallazgo: en 2026 cae el win rate, no hay rachas, Veredicto W12: sin mejora robusta, no se crea Pine W12

### Community 39 - "VW1 motor conjunto"
Cohesion: 0.17
Nodes (5): costs(), joint(), run(), Validación del motor conjunto (reproduce V10 y W10 a precisión de máquina), td_ext()

### Community 40 - "V8 generador de señales"
Cohesion: 0.22
Nodes (6): gen(), htf_ema(), run(), hb(), run_v(), trade_table()

### Community 41 - "Hold-out H7 y anuales"
Cohesion: 0.19
Nodes (5): log(), log(), yearly(), neigh(), stat3()

### Community 42 - "Metodología: tramos y pre-registro"
Cohesion: 0.18
Nodes (13): Ventanas V6: TRAIN 2017-08→2021-12 · VAL 2022→2023 · OOS 2024-01→2026-01, Criterios pre-registrados V7 (ΔCalmar ETH >0 TRAIN y VAL, BTC/DOGE ≥ −0,05, DD ≤ 1 pp), Sellado del tramo 2026 y pre-registro V8 (v8_prereg.txt), Criterio de aceptación accept9, README raíz trading-claude, Carpetas anidadas: no aplanar, Criterios pre-registrados, Datos OHLCV compartidos (csvs/) (+5 more)

### Community 43 - "Serie SHORT: índice y costes"
Cohesion: 0.26
Nodes (10): estrategia short README, Coste 0,05 % comisión + 0,03 % slippage (W8–W11), W1 (EMA 200 + ruptura 75 + ATR 14 + Chandelier 3,5), W4 (base de referencia short), W5 resultados, Perturbación ±1 paso en L, ks, kt (27 vecinos), Tramos W5/W6 (TRAIN 2017-08→2020-12, VALID →2023-06, OOS →2026-01), W4~ (reconstrucción de la lógica w1/W4) (+2 more)

### Community 44 - "W11 backtest"
Cohesion: 0.24
Nodes (8): aux(), backtest(), bounds(), build_signal(), load(), run_cfg(), seg_metrics(), yearly()

### Community 46 - "V10 emulador Pine"
Cohesion: 0.30
Nodes (7): pine_atr(), pine_highest_prev(), pine_rma(), pine_signals(), run_tv(), tv_engine(), tv_stats()

### Community 47 - "V9 emulador Pine"
Cohesion: 0.30
Nodes (7): pine_atr(), pine_highest_prev(), pine_rma(), pine_signals(), run_tv(), tv_engine(), tv_stats()

### Community 48 - "V9 puertas de aceptación"
Cohesion: 0.29
Nodes (9): matched_dd9(), run9(), widx(), wstat(), exp9_refs(), gate(), yearly(), reset_refs() (+1 more)

### Community 49 - "W11 entradas y stops"
Cohesion: 0.26
Nodes (11): Familia registrada rho ∈ {1,00; 0,85; 0,75; 0,70}, W11 resultados, Entrada por pullback fallido hacia la EMA rápida, Entrada por ruptura de mínimos (breakdown), Ideas descartadas W11 (riesgo graduado por extensión, reducir riesgo tras DD, trailing que se aprieta), Reconstrucción de W10 a partir de cifras de referencia, Retirada de la toma parcial en 1H, Vecindario pareado 108 variantes (W11 vs W10) (+3 more)

### Community 50 - "W12 indicadores"
Cohesion: 0.18
Nodes (3): atr_rma(), table(), TF

### Community 51 - "W1 backtest inicial"
Cohesion: 0.31
Nodes (6): atr_rma(), backtest(), metrics(), prepare(), run(), seg_bounds()

### Community 52 - "VW1 estrés: escenarios"
Cohesion: 0.29
Nodes (10): Bootstrap por bloques de 14 días (IC 95 % log-equity), Remuestreo de operaciones (5.000 reordenaciones, DD 5 % peor −39/−41 %), Informe VW1 estrés, Costes realistas (0,05+0,05+0,10 stops+funding 0,01 %) y severos, Dependencia de pocas operaciones grandes (sin las 5 mejores pierde), Ejecución manual (retrasos, horarios de Madrid, señales perdidas), Escenario A: realista a mano (costes realistas + 4 revisiones/día + fallos), Escenario B: malo (costes severos + 20 % señales perdidas + 30 % stops olvidados) (+2 more)

### Community 53 - "V9 emulación TradingView"
Cohesion: 0.31
Nodes (4): btc_ok(), full(), go(), sig()

### Community 54 - "V10 sensibilidad al ancla 1D"
Cohesion: 0.25
Nodes (6): build(), daily_equity(), dstats(), run_anchor(), Ancla de la vela (24 anclas 1D, 4 en 4H) — ruido de temporización, Dependencia del resultado del día de inicio (4H +23 % a +99 %)

### Community 55 - "V9 comparativas"
Cohesion: 0.22
Nodes (3): daily(), met(), LEEME backtest_v9

### Community 56 - "VW1 generador de informe"
Cohesion: 0.31
Nodes (5): cal_wins(), _es(), g(), num(), pct()

### Community 57 - "VW1 motor con TP fijo"
Cohesion: 0.22
Nodes (4): costs(), joint(), check(), run()

### Community 58 - "V10 motor eng10"
Cohesion: 0.29
Nodes (4): engine10(), run10(), gen10(), run10v()

### Community 62 - "V9 comparación a igual DD"
Cohesion: 0.38
Nodes (5): match(), wst(), match(), wst(), scale_risk()

### Community 63 - "W6 resultados"
Cohesion: 0.43
Nodes (6): W6 resultados, Búsqueda aleatoria de 5.000 configuraciones (fallan en OOS), Exposición pasiva en régimen bajista (pierde en todos los tramos), Frontera riesgo → CAGR/DD, Objetivo 1D +500 % no alcanzable, Pyramiding (suspende el OOS)

### Community 67 - "V10 señales v3-v5"
Cohesion: 0.60
Nodes (4): hb(), v3(), v4(), v5()

### Community 68 - "V7 carga CSV"
Cohesion: 0.60
Nodes (4): load(), new_csv(), rd(), rs()

### Community 69 - "V8 carga CSV"
Cohesion: 0.60
Nodes (4): load(), new_csv(), rd(), rs()

### Community 70 - "V8 señales v3-v5"
Cohesion: 0.60
Nodes (4): hb(), v3(), v4(), v5()

### Community 71 - "V9 carga CSV"
Cohesion: 0.60
Nodes (4): load(), new_csv(), rd(), rs()

### Community 72 - "V9 señales v3-v5"
Cohesion: 0.60
Nodes (4): hb(), v3(), v4(), v5()

### Community 73 - "VW1 evaluación de criterios"
Cohesion: 0.60
Nodes (3): evaluate(), g(), rec()

### Community 74 - "Hold-out 2026 y hallazgos"
Cohesion: 0.50
Nodes (4): HOLDOUT26 (2026-01-07 →, test final reservado), Hallazgo: 2026 es test limpio y negativo en 1D/4H para W8/W9, Enmienda: medir variantes también sobre base W10, Hallazgo: W11 no mejora a W10 en 2026 (holdout)

### Community 75 - "VW1 estrés: tablas"
Cohesion: 0.67
Nodes (3): csvt(), num(), tab()

## Knowledge Gaps
- **19 isolated node(s):** `tv_match (paridad cortos con TradingView)`, `Carpetas anidadas: no aplanar`, `Artefactos no recuperados (V5 Pine, informe V6, CSV extra V9, logs V11)`, `~210 variantes descartadas (volatilidad, throttle DD, trinquetes, TP, N×L, multi-velocidad)`, `Rejilla 1D nativa (3.360 combinaciones, 0 mejoran)` (+14 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 280 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Informe cortos y stops` connect `Informe cortos y stops (W12)` to `W12 datos extendidos y rejilla`, `VW1 motor conjunto`, `W12 estudio común y control`, `Serie SHORT: índice y costes`, `W11 backtest`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **What connects `tv_match (paridad cortos con TradingView)`, `Carpetas anidadas: no aplanar`, `Artefactos no recuperados (V5 Pine, informe V6, CSV extra V9, logs V11)` to the rest of the system?**
  _19 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `V6 backtest y búsqueda` be split into smaller, more focused modules?**
  _Cohesion score 0.05707762557077625 - nodes in this community are weakly interconnected._
- **Why does `Informe V7` connect `V7 motor eng7` to `V6 backtest y búsqueda`, `V7 núcleo de evaluación`, `V10 panel y comparación V7`, `Riesgo, costes y paridad TV (largos)`, `Lógica LONG vigente (Donchian+EMA+ATR)`, `Metodología: tramos y pre-registro`, `V7 experimentos`, `V7 laboratorio y diagnóstico`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Should `V10 comparativas V9` be split into smaller, more focused modules?**
  _Cohesion score 0.09390243902439024 - nodes in this community are weakly interconnected._
- **Why does `W9 (W8 + mejoras de calidad por temporalidad)` connect `W8-W10 lógica y resultados SHORT` to `W4 backtest`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Should `V10 experimentos y ensamble` be split into smaller, more focused modules?**
  _Cohesion score 0.11261261261261261 - nodes in this community are weakly interconnected._