# estres_vw1 — VW1 en condiciones adversas

Informe: [`../informe_VW1_estres.md`](../informe_VW1_estres.md). No cambia ningún parámetro de VW1.

Requiere `pip install numba pandas numpy scipy`. Reutiliza datos y señales de [`../backtest_vw1/`](../backtest_vw1/).

| Script | Qué hace | Salida |
|---|---|---|
| `check.py` | comprueba que sin estrés se reproduce VW1 | pantalla |
| `scen.py` | costes, ejecución manual, errores y escenarios conjuntos | `estres_escenarios.csv` |
| `rob.py` | parámetros ±20 %, sin las mejores operaciones, rachas, 12 meses | `estres_parametros.csv`, `estres_sin_mejores.csv`, `estres_rachas.csv`, `estres_12meses.csv` |
| `desc.py` | costes severos de uno en uno | pantalla |
| `audit.py` | auditoría de entradas y retraso de 0 a 12 h | pantalla |
| `mk.py` | genera el informe (las cifras de `desc.py` y `audit.py` están escritas a mano en él) | `../informe_VW1_estres.md` |

`eng_stress.py` es el motor (órdenes en rejilla de 1H) y `lib.py` las utilidades comunes.
