# FASE 4 — Resultados

## Enmiendas al protocolo

### Enmienda 1 (2026-12-23, después de la primera corrida final)
* **Qué pasó.** La primera corrida produjo 49 de 50 resultados (commit `7f6bd84`). Falló `bench3_matrix.py final angles 2` ($\vartheta=0{,}05$) con un `IndexError` en `recovery.py`.
* **Causa.** Con $\varepsilon=10^{-2}$, separar los canales a partir de las dos diagonales amplifica el ruido por encima del umbral en que los datos dejan de informar. Ahí $\Delta=1$, ningún nodo está activo, y el solver se quedaba con una lista vacía.
* **Cambio.** Una línea de `src/herglotzor/recovery.py`: si no hay nodos activos, se conservan los que había. **No cambia ningún parámetro, método, métrica ni criterio.**
* **Qué se había visto.** Los registros de los otros 49 trabajos. No se había generado el resumen ni ningún veredicto.
* **Qué se hace.** Nueva congelación (`FREEZE.json`; la original queda en `FREEZE_1.json`) y repetición de la corrida **completa**, comparada con la primera.
