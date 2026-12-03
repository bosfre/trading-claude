# graficos — curvas de VW1 frente a V10 sola y W10 sola

Visualización del backtest conjunto de [`../backtest_vw1/`](../backtest_vw1/) (modelo «pine»: comisión 0,08 % por lado, sin slippage ni funding; ETH 2017-08-17 → 2026-10-03). No cambia nada de la estrategia ni del motor.

| Archivo | Qué es |
|---|---|
| `dashboard_VW1.html` | Dashboard interactivo (un solo archivo, sin dependencias): filtros de temporalidad (1H/4H/1D) y tramo (TRAIN/VAL/OOS1/OOS2), equity en escala log, drawdown, rentabilidad anual y tablas. Ábrelo en el navegador. |
| `VW1_equity_dd_1h.png` · `_4h.png` · `_1d.png` | Equity (log) + drawdown, ventana completa, con los tramos sombreados. |
| `curvas_VW1.json` | Datos diarios (cierre, máximo y mínimo de la equity), métricas por tramo, rentabilidad anual y lista de operaciones. |
| `exportar_curvas.py` | Ejecuta el motor (`prep_vw.run`) y escribe `curvas_VW1.json`. Reproduce el informe: 1H +14.990 % / −24,8 %, 4H +6.026 % / −26,6 %, 1D +3.506 % / −27,5 %. |
| `construir_dashboard.py` · `plantilla_dashboard.html` | Insertan el JSON en la plantilla → `dashboard_VW1.html`. |
| `graficos_png.py` | Genera los PNG. |

Regenerar (`pip install numba pandas numpy scipy matplotlib`):

```
python exportar_curvas.py && python construir_dashboard.py && python graficos_png.py
```

Notas: las métricas de las fichas y tablas son las exactas del motor (barra a barra); el drawdown de los gráficos se calcula con el máximo y el mínimo diario de la equity, así que puede diferir unas décimas del exacto. Al elegir un tramo, la equity se rebasa a ×1 al inicio del tramo.
