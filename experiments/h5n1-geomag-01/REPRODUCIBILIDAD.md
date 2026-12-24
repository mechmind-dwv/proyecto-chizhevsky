# Reproducibilidad — H5N1–GEOMAG 01

- `PREREGISTRO.md`: hipótesis, definiciones y criterios de refutación,
  escritos el 24-12-2026 antes de calcular.
- `contraste_h5n1.py`: script completo (semilla fija 20261224).
  Dependencias: numpy, pandas. Lee de `datos/`:
  - `Kp_ap_Ap_SN_F107_since_1932.txt` — Kp definitivo GFZ Potsdam
    (descarga pública GFZ; no se versiona por tamaño, regenerable).
  - `usda_flocks.csv` — export del dashboard USDA APHIS de
    detecciones confirmadas en granjas EE. UU.
  - `europe-outbreaks.csv` — Open Avian Flu Dataset (ADIS).
  Las series semanales derivadas y los datos crudos no se versionan
  aquí; se regeneran desde las fuentes oficiales citadas.
- `resultados.json`: salida publicada del contraste. Reejecutar el
  script con los datos regenerados debe reproducirla.
- `INVESTIGACION.md`: revisión bibliográfica con fuentes enlazadas y
  etiquetas de evidencia (establecida / parcial / hipótesis activa).
