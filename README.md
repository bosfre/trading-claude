# trading-claude

Desarrollo y backtest de estrategias de trading sobre Ethereum (TradingView / Pine Script v6 + Python), con tramos TRAIN / VALIDACIÓN / OOS y criterios pre-registrados. Convención: `v` + versión = LONG, `w` + versión = SHORT, `VW` = combinadas.

## Estructura
| Ruta | Qué hay |
|---|---|
| `estrategia long/` | Versiones LONG (tendencia: Donchian + EMA + ATR), v3 … v11: Pine, informes y carpetas `backtest_vN/`. Empieza por [`estrategia long/README.md`](estrategia%20long/README.md). |
| `estrategia short/` | Versiones SHORT w1–w11, `w12/` (estudios sin mejora), `tv_match/` y `ENCARGO_CODEX.md`. Empieza por [`estrategia short/README.md`](estrategia%20short/README.md). |
| `estrategias VW/` | Combinadas LONG + SHORT en un solo Pine (VW1 = V10 + W10). Empieza por [`estrategias VW/README.md`](estrategias%20VW/README.md). |
| `graphify-out/` | Grafo de conocimiento del repo hecho con [graphify](https://pypi.org/project/graphifyy/): `graph.html` (interactivo, se abre en el navegador sin servidor), `GRAPH_REPORT.md` (nodos centrales, comunidades, conexiones) y `graph.json`. Une el código (AST de los 166 `.py`) con los informes (.md/.txt). Los `.pine` no los lee graphify. Actualizar el código: `graphify update .`. |
| `csvs/` | Datos OHLCV compartidos. ETHUSDT 1D/4H/1H (Binance, 2017-08-17 → 2026-01-06); BTCUSDT y DOGEUSDT (15m, 1h, 4h), ETCUSDT (1h, 4h); tres extractos `ETHUSDT-*-2026-01-*.csv` en bruto (timestamp unix en ms); `ext2026/` = ETH/USD 2026-01-06 → noviembre de 2026 (Twelve Data 1H/4H, Alpha Vantage 1D). |

Los backtests calculan la raíz del repo a partir de su propia ubicación (`pip install numba pandas numpy scipy`).

## Notas para quien lea el repo
- En `estrategia long/` varias carpetas están anidadas (`backtest_v6/backtest_v6/`, etc.). **No aplanarlas:** algunos scripts calculan la raíz desde su ubicación (`HERE/../../..`).
- Algunos scripts long conservan rutas absolutas de sesiones anteriores (`/home/claude/...`, `/mnt/user-data/uploads`). Hay que ajustarlas antes de ejecutarlos en otra máquina.
- Los resultados de las versiones no son comparables sin mirar el modelo de costes y los tramos de cada una (ver tabla en `estrategia short/README.md`).
- Para comparar los cortos contra TradingView, ver `estrategia short/tv_match/` (comisión 0,06 % + slippage 0,06 %, ventanas de 2.500 velas en 4H y 1H).
