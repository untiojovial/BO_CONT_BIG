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
| 1 | Laboratorio de alta precisión y falsación | pendiente |
| 2 | Teoría rigurosa y auditoría adversarial | pendiente |
| 3 | Lean 4.20 + Mathlib v4.20.0 | pendiente |
| 4 | Validación computacional congelada | pendiente |
| 5 | Manuscrito y revisión adversarial #2 | pendiente |

### Resultado de la Fase 0, en breve
- **Columna vertebral provisional:** Pilar B (rejillas de Matsubara), con la teoría del potencial del Pilar A para las
  constantes. En las búsquedas realizadas (arXiv, OpenAlex; MathSciNet y zbMATH no eran accesibles) no aparece ninguna
  ley minimax en $\varepsilon$ para la rejilla de Matsubara completa.
- **Pilar C reducido:** el Colapso Escalar es elemental; las preguntas C2.1 y C2.3 colapsan al caso escalar en el modelo
  isótropo (demostrado en `docs/THEORY.md` §0). Solo C2.2 sigue siendo genuinamente matricial.
- **Erratas de la especificación** que afectan a enunciados: la fórmula de capacidad de A2 está invertida (E-003), A1
  necesita precisar el ruido cuando $\infty\in\Omega$ (E-006), y en B1 $h(\omega_k)$ no tiende a 0 (E-007).
- Las hipótesis que debe falsar la Fase 1 (H-B1, H-B2, H-B3) están en `docs/PRIORITY_AUDIT.md` §5. Ninguna está demostrada.

## Documentos

| Archivo | Contenido |
|---|---|
| `docs/PRIORITY_AUDIT.md` | Referencias verificadas (con nivel de verificación), frontera, clasificación (a)/(b)/(c), hipótesis, dictamen |
| `docs/REUSE_AND_OVERLAP.md` | Qué pertenece a `BO_Big`, diccionario de convenciones, separación exacta |
| `docs/THEORY.md` | Demostraciones completas de todo lo etiquetado `[DEM]` |
| `docs/ERRATA_AND_KILLS.md` | Erratas, conjeturas refutadas y delimitaciones |
| `paper/SUBMISSION_CHECKLIST.md` | Tareas reservadas al autor humano |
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

## Estructura prevista

```
upstream/   docs/   src/herglotzor/   tests/   experiments/   results/   lean/   paper/
```

La licencia la elegirá el autor (véase `paper/SUBMISSION_CHECKLIST.md`).
