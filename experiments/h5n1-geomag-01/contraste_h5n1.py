#!/usr/bin/env python3
"""Contraste preregistrado H5N1 (USDA APHIS + Europa ADIS) vs Kp GFZ.
Ver PREREGISTRO.md. Sin escribir en GitHub; taller local."""
import json, numpy as np, pandas as pd
rng = np.random.default_rng(20261224)
BASE = "datos/"

# --- Kp diario GFZ ---
rows = []
for line in open(BASE + "Kp_ap_Ap_SN_F107_since_1932.txt"):
    if line.startswith("#") or not line.strip():
        continue
    p = line.split()
    rows.append((f"{p[0]}-{p[1]}-{p[2]}", max(float(x) for x in p[7:15])))
kp = pd.DataFrame(rows, columns=["fecha", "kp_max_dia"])
kp["fecha"] = pd.to_datetime(kp.fecha)
kp = kp[kp.kp_max_dia >= 0].set_index("fecha")
sem_kp = kp.resample("W-MON", label="left", closed="left").agg(
    kp_max=("kp_max_dia", "max"),
    dias5=("kp_max_dia", lambda s: (s >= 5).sum()),
    dias7=("kp_max_dia", lambda s: (s >= 7).sum()))

# --- H5N1 EE. UU. USDA ---
us = pd.read_csv(BASE + "usda_flocks.csv")
us["fecha"] = pd.to_datetime(us["Confirmed Diagnosis"])
sem_us = us.set_index("fecha").resample("W-MON", label="left", closed="left").size()
sem_us.name = "brotes_us"

# --- H5N1 Europa ADIS/OAFD ---
eu = pd.read_csv(BASE + "europe-outbreaks.csv")
eu = eu[eu["HPAI strain"] == "H5N1"].copy()
eu["fecha"] = pd.to_datetime(eu["Confirmed date"])
sem_eu = eu.set_index("fecha").resample("W-MON", label="left", closed="left")["Outbreaks"].sum()
sem_eu.name = "brotes_eu"

def diseno(df, col_kp, lag):
    d = df.copy()
    d["kp_lag"] = d[col_kp].shift(lag)
    d["y"] = np.log1p(d["brotes"])
    d["y_prev"] = d["y"].shift(1)
    sem = d.index.isocalendar().week.astype(float)
    d["sin1"], d["cos1"] = np.sin(2*np.pi*sem/52.18), np.cos(2*np.pi*sem/52.18)
    d["sin2"], d["cos2"] = np.sin(4*np.pi*sem/52.18), np.cos(4*np.pi*sem/52.18)
    d["anio"] = d.index.year - 2022
    return d.dropna(subset=["kp_lag", "y_prev"])

def ols(d, cols):
    X = np.column_stack([np.ones(len(d))] + [d[c].values for c in cols])
    beta, *_ = np.linalg.lstsq(X, d["y"].values, rcond=None)
    resid = d["y"].values - X @ beta
    return beta, resid

def contraste(df, etiqueta):
    out = {}
    for col in ["kp_max", "dias5"]:
        for lag in [0, 2, 4, 8]:
            d = diseno(df, col, lag)
            cols = ["kp_lag", "y_prev", "sin1", "cos1", "sin2", "cos2", "anio"]
            beta, _ = ols(d, cols)
            # permutación por bloques de 13 semanas sobre kp_lag
            v = d["kp_lag"].values.copy(); n = len(v); cnt = 0; N = 2000
            bloques = [v[i:i+13] for i in range(0, n, 13)]
            for _ in range(N):
                perm = np.concatenate([bloques[i] for i in rng.permutation(len(bloques))])[:n]
                dd = d.assign(kp_lag=perm)
                b, _ = ols(dd, cols)
                cnt += abs(b[1]) >= abs(beta[1])
            out[f"{col}_lag{lag}"] = dict(beta=float(beta[1]), p_perm=(cnt+1)/(N+1),
                                          p_bonf=min(1.0, (cnt+1)/(N+1)*8), n=int(n))
    print(etiqueta, json.dumps(out, indent=1))
    return out

res = {}
# En muestra EE. UU. 2022-02..2024-12
df = sem_kp.join(sem_us.rename("brotes")).fillna({"brotes": 0})
res["us_2022_2024"] = contraste(df.loc["2022-02-07":"2024-12-31"], "US en muestra")
# Eras por separado, lag/obs que salga mejor se mira en todas (declarado c)
res["us_2022_2023"] = contraste(df.loc["2022-02-07":"2023-12-31"], "US 2022-2023")
res["us_2024"] = contraste(df.loc["2024-01-01":"2024-12-31"], "US 2024")
# Fuera de muestra 2025-2026
res["us_2025_2026"] = contraste(df.loc["2025-01-01":"2026-12-31"], "US fuera de muestra")
# Europa secundaria 2020-2023-03
dfe = sem_kp.join(sem_eu.rename("brotes")).fillna({"brotes": 0})
res["eu_2020_2023"] = contraste(dfe.loc["2020-01-01":"2023-03-31"], "Europa")

# Correlación cruda sin controles (la de la tabla) para comparar
d = df.loc["2022-02-07":"2024-12-31"]
res["cruda_us"] = {f"lag{l}": float(np.corrcoef(d.kp_max.shift(l).fillna(0), d.brotes)[0,1])
                   for l in [0,2,4,8]}
# Tormentas Kp>=7 y brotes en +-2 semanas (descriptivo)
tormentas = kp[(kp.kp_max_dia >= 7) & (kp.index >= "2021-01-01") & (kp.index <= "2024-12-31")]
res["dias_kp7_2021_2024"] = int(len(tormentas))
json.dump(res, open("resultados.json", "w"), indent=1)
df.to_csv("serie_semanal_us.csv"); dfe.to_csv("serie_semanal_eu.csv")
print("cruda", res["cruda_us"], "dias Kp>=7 2021-2024:", res["dias_kp7_2021_2024"])
