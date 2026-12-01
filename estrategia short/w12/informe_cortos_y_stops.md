# Estudio de cortos (W) y del stop inicial

Fecha: 2026-11-30. ETH 2017-08-17 → 2026-11-30. Resultados en rentabilidad / caída máxima.

> **Corrección (2026-12-01):** este informe dice que W11 no se había visto en 2026. No es así: `W12_resultados.md` (2026-11-20) ya lo midió y obtuvo la misma conclusión (W11 por debajo de W10 en las tres temporalidades). Los costes usados aquí son además menores que los confirmados entonces (0,06 % de comisión + 0,06 % de slippage por lado).

## Conclusión
**No he encontrado una mejora robusta de los cortos ni del stop inicial. VW1 (con W10) se queda como está.**
- W11 mejoraba a W10 hasta enero de 2026, pero en 2026 (tramo posterior a su diseño) queda por debajo en las tres temporalidades.
- 9 ideas nuevas: solo «salir si la ruptura falla» (X5) pasa el criterio, y solo sobre W11, con ganancia pequeña; resta en 1H 2024-25 y empeora en BTC y DOGE. Rechazada.
- 10 cambios del stop inicial por lado: ninguno pasa.
- Subir el riesgo de los cortos sube rentabilidad y caída: es apalancamiento, no una mejora.

## Stop inicial (VW1 actual)
- Largo: precio de entrada − 5 × ATR. Mediana 9-11 % por debajo (rango aprox. 4-30 %).
- Corto: cierre de la vela de señal + 3 × ATR (2 × en 1D). Mediana 5-6 % por encima (rango aprox. 1-14 %).
- No es un porcentaje fijo; el tamaño se ajusta a esa distancia. Después es trailing.
- En el Pine el stop del largo se activa al cerrar la primera vela; activarlo desde la entrada no cambia el resultado.

| TF | Lado | Ops | Acierto | Ganancia media | Pérdida media (cuenta) | Pérdida mediana (precio) | Capital multiplicado por |
|---|---|---:|---:|---:|---:|---:|---:|
| 1H | largos | 141 | 43 % | 8,97 % | -2,69 % | -5,2 % | 17,9 |
| 1H | cortos | 134 | 54 % | 5,80 % | -2,80 % | -2,5 % | 9,6 |
| 4H | largos | 126 | 44 % | 8,35 % | -2,53 % | -4,9 % | 11,6 |
| 4H | cortos | 203 | 42 % | 5,03 % | -2,06 % | -2,6 % | 5,2 |
| 1D | largos | 102 | 46 % | 8,20 % | -3,11 % | -6,8 % | 6,4 |
| 1D | cortos | 118 | 47 % | 7,16 % | -3,17 % | -2,6 % | 5,3 |

(«Capital multiplicado por» = producto de los retornos de las operaciones de ese lado dentro de VW1.)

## Qué falla en los cortos (W10, 2017 → 2026-01)
- 62-68 % de las perdedoras nunca llegan a ir ganando medio stop: el precio rebota justo tras la entrada.
- Las ganadoras capturan (mediana) el 40-48 % del mejor recorrido a favor.
- Las 5 mejores operaciones suponen el 45-54 % de la suma neta de retornos.
- Años alcistas (2020, 2021): resultado nulo o negativo.
- El filtro de régimen alcista (BTC o SMA 200 días) no ayuda: históricamente los cortos con BTC sobre su media rindieron igual o mejor.

## Cortos solos, 2017-08 → 2026-01-10 (0,05 % + 0,03 % por lado)

| Versión | 1H | 4H | 1D |
|---|---:|---:|---:|
| W10 (la de VW1) | +905 % / -18 % | +411 % / -24 % | +506 % / -21 % |
| W11 | +1.160 % / -18 % | +513 % / -21 % | +826 % / -20 % |
| W11 + salida si ruptura falla | +1.166 % / -21 % | +569 % / -20 % | +837 % / -20 % |
| W10 + solo con BTC bajista | +208 % / -25 % | +164 % / -25 % | +254 % / -20 % |

## Cortos solos, 2026-01-11 → 11-30

| Versión | 1H | 4H | 1D |
|---|---:|---:|---:|
| W10 (la de VW1) | +17 % / -25 % | +10 % / -22 % | -8 % / -23 % |
| W11 | +16 % / -27 % | +8 % / -22 % | -16 % / -27 % |
| W11 + salida si ruptura falla | +19 % / -26 % | +10 % / -22 % | -16 % / -27 % |
| W10 + solo con BTC bajista | +28 % / -20 % | +19 % / -18 % | +1 % / -13 % |

F1 mejora 2026 pero pierde más de la mitad de la rentabilidad 2017-26: elegirlo por 2026 sería sobreajuste.

## Las 9 variantes (criterio: Calmar mejor en TRAIN y VAL en 2/3 TF, más rentabilidad 2017-26 en 2/3 y Calmar 2024-25 no peor en 2/3)

| Base | Variante | TF con TRAIN y VAL mejores | TF con más rent. | TF 2024-25 no peor | Pasa |
|---|---|---:|---:|---:|---|
| W11 | solo con BTC bajista | 0 | 0 | 1 | no |
| W11 | mitad de riesgo con BTC alcista | 0 | 0 | 1 | no |
| W11 | solo con ETH/BTC debil | 0 | 0 | 1 | no |
| W11 | solo con ETH bajo SMA 200d | 0 | 0 | 0 | no |
| W11 | stop a entrada tras +1R | 0 | 2 | 3 | no |
| W11 | stop a entrada tras +2R | 0 | 0 | 3 | no |
| W11 | salir a 72 h sin ganancia | 0 | 0 | 2 | no |
| W11 | salir a 168 h sin ganancia | 0 | 0 | 3 | no |
| W11 | salir si ruptura fallida (72 h) | 2 | 3 | 2 | sí |
| W10 | solo con BTC bajista | 0 | 0 | 1 | no |
| W10 | mitad de riesgo con BTC alcista | 0 | 0 | 1 | no |
| W10 | solo con ETH/BTC debil | 0 | 0 | 1 | no |
| W10 | solo con ETH bajo SMA 200d | 0 | 0 | 0 | no |
| W10 | stop a entrada tras +1R | 0 | 1 | 3 | no |
| W10 | stop a entrada tras +2R | 0 | 0 | 3 | no |
| W10 | salir a 72 h sin ganancia | 0 | 0 | 2 | no |
| W10 | salir a 168 h sin ganancia | 0 | 0 | 3 | no |
| W10 | salir si ruptura fallida (72 h) | 1 | 3 | 2 | no |

## Stop inicial en largos, cada lado solo, 0,08 % por lado, 2017-08 → 2026-11

| Stop | 1H | 4H | 1D | 2026: 1H / 4H / 1D |
|---|---:|---:|---:|---:|
| actual | +1.687 % / -20 % | +1.060 % / -17 % | +540 % / -26 % | +11 / -12 · +2 / -11 · -12 / -13 |
| ATR x0.5 | +15.828 % / -36 % | +7.231 % / -29 % | +2.116 % / -36 % | +7 / -25 · +2 / -21 · -17 / -18 |
| ATR x0.67 | +5.509 % / -33 % | +3.193 % / -22 % | +1.191 % / -33 % | +6 / -23 · +4 / -14 · -15 / -16 |
| ATR x0.83 | +2.861 % / -24 % | +1.731 % / -19 % | +819 % / -30 % | +13 / -14 · +3 / -13 · -14 / -14 |
| ATR x1.2 | +1.061 % / -17 % | +705 % / -14 % | +386 % / -23 % | +10 / -10 · +2 / -9 · -11 / -11 |
| ATR x1.4 | +741 % / -15 % | +515 % / -12 % | +297 % / -20 % | +8 / -8 · +2 / -8 · -9 / -10 |
| fijo 2 % | +54.394 % / -55 % | +25.387 % / -56 % | +2.543 % / -71 % | -27 / -46 · -24 / -41 · -26 / -28 |
| fijo 3 % | +116.406 % / -45 % | +17.533 % / -56 % | +5.134 % / -52 % | +6 / -28 · -12 / -37 · -34 / -34 |
| fijo 5 % | +9.463 % / -39 % | +3.648 % / -36 % | +3.002 % / -34 % | -3 / -21 · +1 / -15 · -15 / -15 |
| fijo 8 % | +1.392 % / -27 % | +1.229 % / -23 % | +1.082 % / -29 % | +1 / -10 · -1 / -10 · -13 / -13 |
| fijo 12 % | +581 % / -20 % | +466 % / -20 % | +422 % / -21 % | +1 / -7 · -0 / -7 · -9 / -10 |

## Stop inicial en cortos (W10), cada lado solo, 0,08 % por lado, 2017-08 → 2026-11

| Stop | 1H | 4H | 1D | 2026: 1H / 4H / 1D |
|---|---:|---:|---:|---:|
| actual | +1.075 % / -25 % | +462 % / -26 % | +455 % / -23 % | +17 / -25 · +10 / -22 · -8 / -23 |
| ATR x0.5 | +3.836 % / -33 % | +1.877 % / -42 % | +937 % / -30 % | +27 / -31 · +24 / -35 · +2 / -27 |
| ATR x0.67 | +2.089 % / -33 % | +993 % / -36 % | +768 % / -31 % | +15 / -33 · +15 / -28 · -1 / -30 |
| ATR x0.83 | +1.559 % / -31 % | +630 % / -30 % | +687 % / -27 % | +15 / -31 · +7 / -26 · -6 / -27 |
| ATR x1.2 | +722 % / -21 % | +346 % / -23 % | +347 % / -20 % | +15 / -21 · +9 / -19 · -2 / -20 |
| ATR x1.4 | +531 % / -19 % | +271 % / -20 % | +275 % / -17 % | +13 / -19 · +8 / -16 · -1 / -17 |
| fijo 2 % | +4.761 % / -40 % | +3.097 % / -63 % | +565 % / -34 % | +24 / -30 · +12 / -44 · +4 / -28 |
| fijo 3 % | +4.935 % / -33 % | +2.001 % / -41 % | +763 % / -39 % | +23 / -33 · +17 / -32 · -7 / -27 |
| fijo 5 % | +1.346 % / -24 % | +715 % / -30 % | +426 % / -24 % | +16 / -23 · +10 / -21 · -1 / -18 |
| fijo 8 % | +481 % / -16 % | +274 % / -20 % | +169 % / -15 % | +11 / -15 · +7 / -14 · -2 / -11 |
| fijo 12 % | +230 % / -12 % | +143 % / -15 % | +93 % / -10 % | +7 / -10 · +5 / -10 · -1 / -8 |

Un stop más estrecho permite más tamaño con el mismo riesgo: por eso suben a la vez rentabilidad y caída. En largos, frente a subir el riesgo hasta la misma caída (2017 → ene 2026), el stop estrecho gana en 4H (x0,5, x0,67 y x0,83), pero en 1H solo con x0,5 y x0,67 y en 1D solo con x0,67 y x0,83. Además empeora el Calmar de 2022-23 en 1H, y en 4H con x0,5 y x0,67, y no mejora 1H en 2026: no se acepta. Versiones anteriores del proyecto ya descartaron estrechar el stop del largo.

## Subir el riesgo de los cortos dentro de VW1

| Riesgo cortos | 2017-26 1H | 4H | 1D | 2026 1H | 4H | 1D |
|---|---:|---:|---:|---:|---:|---:|
| x0.5 | +6.157 % / -22 % | +2.773 % / -22 % | +1.545 % / -25 % | +30 % / -15 % | +12 % / -15 % | -10 % / -12 % |
| x1 | +17.024 % / -25 % | +5.965 % / -27 % | +3.295 % / -27 % | +49 % / -21 % | +20 % / -24 % | -9 % / -18 % |
| x1.25 | +27.038 % / -28 % | +8.194 % / -29 % | +4.468 % / -29 % | +59 % / -23 % | +23 % / -29 % | -9 % / -20 % |
| x1.5 | +38.541 % / -32 % | +11.077 % / -33 % | +5.755 % / -30 % | +65 % / -25 % | +26 % / -32 % | -8 % / -22 % |

## Método y límites
- Motores originales (`backtest_w11.py`, `eng_vw.py`); controles: sin cambios reproducen las cifras publicadas de W10 y W11 y la curva de VW1.
- Criterios escritos antes de ejecutar (`prereg.txt`); la comparación sobre base W10 se añadió después de ver W11 en 2026.
- Datos: CSV del repositorio y Twelve Data desde 2026-01. Sin funding. Nada verificado en TradingView.
- El tramo 2026 ya está usado: nuevas ideas no tendrán un examen limpio hasta que haya datos nuevos.
- Código: `estrategia short/w12/` (comun.py, motor.py, paso1-6, diag1-2).
