# Preregistro — Actividad geomagnética y gripe aviar H5N1

Fecha: 2026-12-24. Escrito antes de calcular ninguna correlación.
Hipótesis de Benjamín Cabeza Durán (tabla de coincidencias 2021-2024):
las tormentas geomagnéticas se asocian a explosiones/expansiones de
HPAI H5N1. Mecanismos propuestos vía Chizhevsky: radiación cósmica
mutagénica, campos que afectan navegación migratoria, estrés
inmunológico, cambios climáticos rápidos. Este contraste prueba la
asociación temporal, no el mecanismo.

## Definiciones cerradas

- Observable primario H5N1: detecciones confirmadas semanales en
  granjas comerciales y de traspatio EE. UU., USDA APHIS (export CSV
  del dashboard oficial), fecha de diagnóstico confirmado. Serie
  2022-02-08 en adelante. Límite declarado: solo EE. UU., solo
  aves domésticas, fecha de confirmación (no de infección), esfuerzo
  de vigilancia no constante.
- Observable secundario: brotes H5N1 semanales en Europa, Open Avian
  Flu Dataset (ADIS), 2020-01 a 2023-03 (la serie se corta ahí).
- Observable geomagnético: Kp de GFZ Potsdam (definitivo). Por semana:
  Kp máximo, nº de días con Kp≥5 y nº de días con Kp≥7.
- Ventana en muestra: 2022-02 a 2024-12 (la de su tabla).
  Fuera de muestra: 2025-01 a 2026-12, solo si la señal sobrevive.
- Lags declarados: tormenta precede al brote en 0, 2, 4 y 8 semanas
  (Kp semanal desplazado). Sin otros lags en el contraste primario.
- Controles obligados: estacionalidad (semana del año, sen/cos anual
  y semestral), tendencia anual (año como covariable) y
  autocorrelación (brotes semana anterior). Sospechoso nº 1:
  tendencia compartida 2021-2024 hacia máximo solar = artefacto de era.
- Modelo: regresión Poisson/OLS sobre log(1+brotes) con covariables;
  permutación por bloques de 13 semanas para el p-valor del término Kp.
  Corrección Bonferroni por los 4 lags × 2 observables Kp (máx, días≥5).
  Días Kp≥7: descriptivo, demasiado raros para modelo semanal.

## Criterios de refutación (cada uno pasa o cae)

(a) Signo: coeficiente Kp positivo en al menos un lag declarado.
(b) Significancia: p permutación corregido Bonferroni < 0,05 con
    controles de estación, año y autocorrelación puestos.
(c) Robustez de era: el signo positivo se mantiene en 2022-2023 y en
    2024 por separado (no solo al juntar años con tendencias opuestas).
(d) Si (a)-(c) pasan, fuera de muestra 2025-2026 con mismo signo y
    p < 0,05 sin corregir en el lag ganador declarado.

Si (b) o (c) caen, la hipótesis en esta forma cae: la coincidencia de
la tabla se explica por estación/tendencia, y cualquier resto queda
como pista bajo sospecha, no como descubrimiento.
