# Puerta de calidad para el envío a una revista Q1

Dos piezas. Un **programa** comprueba lo que una máquina puede comprobar. Una **revisión guiada** cubre lo que hay que leer.

## El programa

```bash
python3 paper/quality_gate.py            # rápido, 1 s
python3 paper/quality_gate.py --full     # añade una compilación limpia de LaTeX, 6 s
python3 paper/quality_gate.py --submit   # añade lo que solo puede cerrar el autor; hoy falla, y debe fallar
```

| Comprobación | Qué detecta |
|---|---|
| números | un número escrito a mano, una macro o tabla que no sale de `results/` |
| estructura y resumen | resumen de más de 250 palabras; falta de tabla de resultados, limitaciones, apéndices, MSC o palabras clave |
| etiquetas, enunciados | referencias rotas o repetidas; figuras y tablas sin mencionar |
| demostraciones | un teorema, lema, proposición o corolario sin prueba |
| bibliografía | citas sin entrada, entradas sin citar, sin identificador o sin nivel de verificación |
| lenguaje | «clearly», «it is easy to see», adjetivos de venta, «formally verified» sin decir qué, restos de borrador |
| Lean | `sorry` o axiomas propios; diferencias entre la biblioteca, el apéndice B y los documentos; código cambiado desde la última verificación |
| integridad | protocolo de la Fase 4 modificado; archivos de `BO_Big` dentro del repositorio |
| figuras | mapas de bits, fuentes sin incrustar, figuras que sobran o faltan |
| revisión | hallazgos de `paper/REVIEWER_2_AUDIT.md` abiertos; texto cambiado desde la última revisión |
| compilación (`--full`) | errores, avisos de referencias, cajas desbordadas, páginas fuera de 24–34, PDF que no corresponde al texto |
| autor (`--submit`) | huecos `\humantodo`, casillas de `paper/SUBMISSION_CHECKLIST.md`, licencia |

**Lo que no hace:** no juzga si una demostración es correcta, si el resultado es nuevo ni si una revista lo aceptará. `tests/test_phase5.py` introduce trece defectos a propósito y comprueba que los detecta.

## Los hooks de Claude Code (`.claude/settings.json`)

| Cuándo | Qué pasa |
|---|---|
| Claude edita `paper/`, `lean/`, `docs/` o `README.md` | comprobación rápida; Claude ve lo que ha quedado roto. No bloquea |
| Claude va a editar el protocolo congelado o `BO_Big` | se deniega |
| Claude va a hacer `git push` | puerta completa; si algo falla, no se publica |
| Claude termina una tarea | si el manuscrito cambió desde la última revisión o algo falla, se le pide que lo revise o que avise. Una sola vez por cada versión |

La revisión se lanza también a mano con `/revision-q1` (o `/revision-q1 todo`).

- **Verlos o apagarlos:** `/hooks`. Para quitarlos del todo, borra la sección `hooks` de `.claude/settings.json`.
- **Push urgente:** `git push --no-verify`. Claude solo debe usarlo si tú se lo pides.
- **Límite:** los avisos al editar solo ven las herramientas de edición. Un archivo cambiado desde la terminal se detecta en el push y al terminar.

## El hook de git, para cuando trabajes sin Claude

```bash
git config core.hooksPath .githooks      # una vez en cada copia del repositorio
```
Cada `git push` pasará por la puerta completa. Hace falta Python 3. Sin LaTeX instalado, avisa de que la compilación no se ha comprobado.
