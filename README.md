# HERGLOTZ-OR

**Título provisional:** *Condenser Capacity, Discrete Matsubara Grids, and Non-Commutative Optimal Recovery for
Herglotz–Nevanlinna Spectral Measures.*

Proyecto de investigación independiente que extiende el núcleo de análisis complejo y recuperación óptima de
[`untiojovial/BO_Big`](https://github.com/untiojovial/BO_Big) (caso escalar con un solo intervalo espectral) hacia una
teoría general de recuperación óptima para funciones de Herglotz–Nevanlinna y medidas espectrales.

La especificación que gobierna el proyecto es [`HERGLOTZ_OR_PROMPT.pdf`](HERGLOTZ_OR_PROMPT.pdf)
(SHA-256 `e8f26499099a9ea3ea43df315f8f2d2b9f1bb259fc52a49d3e2b29478e19d1bd`).

## Estado

| Fase | Contenido | Estado |
|---|---|---|
| 0 | Auditoría de `BO_Big` y prioridad científica | **Cerrada** (2026-12-23) |
| 1 | Laboratorio de alta precisión y falsación | **Cerrada** (2026-12-23), GO para los Pilares A, B y D |
| 2 | Teoría rigurosa y auditoría adversarial | **cerrada**, pendiente de lectura humana: Teoremas 1–3 y dos proposiciones matriciales (`docs/THEORY.md`) |
| 3 | Lean 4.20 + Mathlib v4.20.0 | **cerrada** y ampliada en la Fase 5: 31 teoremas sin `sorry`, con las cotas inferiores del problema sin brecha; la constante exacta y los Teoremas 2 y 3 siguen en papel (`docs/LEAN_STATUS.md`) |
| 4 | Validación computacional congelada | **cerrada**, con una enmienda: todos los criterios cumplidos salvo B1.4 en un caso; la regla minimax da la mejor garantía, no el menor error medio (`docs/PHASE4_RESULTS.md`) |
| 5 | Manuscrito y revisión adversarial #2 | **cerrada** en lo que puede hacer el agente: `paper/main.pdf`, `paper/REVIEWER_2_AUDIT.md`; el envío depende de `paper/SUBMISSION_CHECKLIST.md` |

### Resultado de la Fase 0, en breve
- **Columna vertebral provisional:** Pilar B (rejillas de Matsubara), con la teoría del potencial del Pilar A para las
  constantes. En las búsquedas realizadas (arXiv, OpenAlex; MathSciNet y zbMATH no eran accesibles) no aparece ninguna
  ley minimax en $\varepsilon$ para la rejilla de Matsubara completa.
- **Pilar C reducido:** el Colapso Escalar es elemental; las preguntas C2.1 y C2.3 colapsan al caso escalar en el modelo
  isótropo (demostrado en `docs/THEORY.md` §0). Solo C2.2 sigue siendo genuinamente matricial.
- **Erratas de la especificación** que afectan a enunciados: la fórmula de capacidad de A2 está invertida (E-003), A1
  necesita precisar el ruido cuando $\infty\in\Omega$ (E-006), y en B1 $h(\omega_k)$ no tiende a 0 (E-007).

### Resultado de la Fase 1, en breve
- **Ley de la rejilla de Matsubara** `[CONJ]`: un problema de equilibrio con restricción predice $\log(1/\Delta_\varepsilon)$ sin parámetros ajustados. Tres regímenes:
  $L/\log L$ (espectro acotado), $\sqrt{8/\pi}\sqrt{a\beta L}$ (semirrecta con brecha) y $\Delta\asymp L^{-\beta\eta/\pi}$ (densidad suavizada sin brecha), con $L=\log(1/\varepsilon)$.
- El tercer régimen tiene cotas explícitas por ambos lados y prueba esbozada. Ninguno está demostrado todavía por completo.
- El Pilar C (matrices) no sostiene un pilar propio: quedan dos proposiciones breves.
- Detalle, reservas y Go/No-Go: `docs/PHASE1_DISCOVERY.md`. Tablas: `results/phase1/SUMMARY.md`.

### Resultado de la Fase 4, en breve
- La ley $\varepsilon^\gamma$ se confirma en once niveles de ruido, con valores certificados. Entre 4 y 14 frecuencias bien elegidas pierden menos de un factor 2 frente a 200, hasta $\varepsilon=10^{-12}$.
- En la rejilla de Matsubara, los intervalos certificados contienen el valor verdadero en las 30 600 pruebas. Con ruido aleatorio, la regla minimax **nunca** fue la de menor error medio.
- Con dos orbitales y proyecciones conocidas, el exponente pasa de 0,560 a 0,738: 254 veces mejor cota en $\varepsilon=10^{-12}$ con bandas ortogonales.

### Resultado de la Fase 5, en breve
- Manuscrito en inglés, con todos los números generados desde los datos. Resultados nuevos: la ley de la rejilla resiste pesos en el ruido, banda finita y ruido aleatorio (`docs/THEORY.md` §1.8).
- **No está listo para enviarse:** faltan la lectura humana de las pruebas que no están en Lean, la lectura de las referencias y las decisiones del autor.

## Documentos

| Archivo | Contenido |
|---|---|
| `docs/PRIORITY_AUDIT.md` | Referencias verificadas (con nivel de verificación), frontera, clasificación (a)/(b)/(c), hipótesis, dictamen |
| `docs/REUSE_AND_OVERLAP.md` | Qué pertenece a `BO_Big`, diccionario de convenciones, separación exacta |
| `docs/THEORY.md` | Demostraciones completas de todo lo etiquetado `[DEM]` |
| `docs/ERRATA_AND_KILLS.md` | Erratas, conjeturas refutadas y delimitaciones |
| `docs/ADVERSARIAL_MATH_AUDIT.md` | Auditoría hostil de cada demostración |
| `docs/LEAN_STATUS.md` | Salida de `#print axioms` e inventario: qué está en Lean y qué en papel |
| `docs/PHASE1_DISCOVERY.md` | Experimentos 1A–1D, evidencia, reservas y decisión Go/No-Go |
| `docs/PROTOCOL_EXPERIMENTS.md` | Protocolo de la Fase 4, congelado antes de las corridas finales |
| `docs/PHASE4_RESULTS.md` | Enmienda, veredictos, lectura de los resultados y limitaciones |
| `paper/main.pdf` | El manuscrito |
| `paper/REVIEWER_2_AUDIT.md` | Informe hostil simulado y qué se hizo con cada hallazgo |
| `paper/SUBMISSION_CHECKLIST.md` | Tareas reservadas al autor humano |
| `docs/QUALITY_GATE.md` | Puerta de calidad y hooks: qué comprueban, cómo se usan y cómo se apagan |
| `docs/REPRODUCIBILITY.md` | Equipo, versiones y comando de cada tabla y figura |
| `upstream/BO_BIG_MANIFEST.json` | Commit fijado y SHA-256 de todos los archivos de `BO_Big` |

## Reglas
- `BO_Big` es **solo lectura**, fijado en `89c74d7aec0e90a352f1a9ef3eb0f8ae6b04e30d`. Su copia local vive fuera de este
  repositorio. Comprobación:
  ```bash
  git clone https://github.com/untiojovial/BO_Big /tmp/bo_big_ref
  git -C /tmp/bo_big_ref checkout 89c74d7aec0e90a352f1a9ef3eb0f8ae6b04e30d
  python upstream/bo_big_manifest.py verify /tmp/bo_big_ref
  ```
- Toda afirmación matemática lleva una etiqueta: `[DEM]`, `[LEAN]`, `[ARB]`, `[NUM]`, `[CONJ]` o `[CONOCIDO]`.
- Nunca se inventa una cita. Lo no leído se marca «pendiente de cotejo en original».

## Reproducir la Fase 1
```bash
uv venv .venv && uv pip install -p .venv -e '.[test,plots]'
export OPENBLAS_NUM_THREADS=1
.venv/bin/python -m pytest -q                              # unos segundos
.venv/bin/python experiments/phase1/exp1b_matsubara.py 5 5 2,4,6   # un caso; el uso está en la cabecera de cada script
.venv/bin/python experiments/phase1/summarise.py           # rehace las tablas
```

## Reproducir la Fase 3
Hace falta [elan](https://github.com/leanprover/elan). La caché de Mathlib ocupa unos 6 GB.
```bash
cd lean && lake exe cache get
CLEAN=1 ./verify.sh          # unos 3 minutos y medio con 4 núcleos
```

## Reproducir la Fase 4
```bash
export OPENBLAS_NUM_THREADS=1
experiments/phase4/run.sh final 4                          # 18 minutos con 4 núcleos; rehace results/phase4
.venv/bin/python experiments/phase4/common.py check        # protocolo y código sin cambios desde la congelación
.venv/bin/python experiments/phase4_extra/equilibrium_margin.py 14   # exploratorio, fuera del protocolo
```

## Reproducir la Fase 5
```bash
.venv/bin/python paper/make_macros.py && .venv/bin/python paper/make_figures.py
cd paper && latexmk -pdf main.tex && cd ..
python3 paper/quality_gate.py --full                       # --submit añade lo que falta por parte del autor
```

## Estructura

```
upstream/   docs/   src/herglotzor/   tests/   experiments/   results/   lean/   paper/
```

La licencia la elegirá el autor (véase `paper/SUBMISSION_CHECKLIST.md`).
