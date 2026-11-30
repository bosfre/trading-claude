"""Datos comunes del estudio de cortos: CSV del repo (hasta 2026-01) + Twelve Data 1h hasta 2026-11-30."""
import os, sys, numpy as np, pandas as pd
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
VW = os.path.join(ROOT, "estrategias VW", "vw1")
sys.path.insert(0, os.path.join(VW, "backtest_vw1")); sys.path.insert(0, os.path.join(VW, "stops_tp"))
import prep_vw as P, data8, eng_vw, run_tp          # noqa: E402
W = P.W
data8.td_1h = run_tp.td_ext; P._S = None; P._CACHE.clear()
TFS = ("1h", "4h", "1d")
T = pd.Timestamp
SEG = {"TRAIN": (T("2017-08-17"), T("2022-01-01")), "VAL": (T("2022-01-01"), T("2024-01-01")),
       "OOS1": (T("2024-01-01"), T("2026-01-11")), "N2026": (T("2026-01-11"), T("2026-12-31")),
       "DEV": (T("2017-08-17"), T("2026-01-11")), "FULL": (T("2017-08-17"), T("2026-12-31"))}
def df(asset, tf): return P.series()[(asset, tf)].df
