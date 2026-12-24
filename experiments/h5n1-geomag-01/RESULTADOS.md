# Resultados — H5N1–GEOMAG 01

Datos: detecciones semanales USDA APHIS en granjas EE. UU. 2022-02 a
2026-12 (2.361 registros), brotes H5N1 Europa ADIS/Open Avian Flu
Dataset 2020-2023-03, Kp definitivo GFZ Potsdam. Modelo:
log(1+brotes) ~ Kp(lag) + brotes semana anterior + estacionalidad
anual/semestral + tendencia anual; permutación por bloques de 13
semanas; Bonferroni ×8 (4 lags × 2 observables Kp).

## Veredicto contra los criterios preregistrados

- (a) Signo positivo: PASA a lag 2 semanas (beta Kp_max +0,084;
  días Kp≥5 +0,130 por día de tormenta en la semana).
- (b) Significancia corregida: **CAE**. Mejor p Bonferroni en muestra
  2022-2024: 0,108 (días Kp≥5, lag 2). Ningún lag/observable < 0,05.
- (c) Robustez de era: signo positivo a lag 2 en 2022-2023
  (días Kp≥5 beta +0,191, p Bonf 0,012) y en 2024 (+0,049, p 1,0),
  pero la fuerza vive casi toda en 2022-2023.
- (d) Fuera de muestra 2025-2026: **el signo se invierte**
  (días Kp≥5 lag 2 beta −0,090, p 0,11; Kp_max lag 2 beta −0,011).

La correlación cruda sin controles ya era casi cero (r entre −0,04 y
+0,04 según lag): la tabla de coincidencias escoge tormentas
memorables dentro de años de brotes casi continuos —20 días Kp≥7 en
2021-2024— y estación más tendencia explican el resto. Europa tampoco
confirma el lag: positivo a lag 0 (p Bonf 0,12), nulo a lag 2.

## Pista bajo sospecha

El lag 2 con días de tormenta en 2022-2023 es el único resto con
fuerza, y muere fuera de muestra. Puede ser ruido de subgrupo, cambio
de vigilancia, o observable equivocado. No es descubrimiento ni
material para compartir como evidencia.

Números completos en `resultados.json`.
