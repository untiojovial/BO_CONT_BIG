---
name: revision-q1
description: Revisión hostil del manuscrito de HERGLOTZ-OR antes de enviarlo a una revista Q1. Úsala cuando cambie paper/main.tex, cuando lo pida el hook de cierre o cuando el usuario pida revisar, auditar o preparar el envío.
---

# Revisión Q1

La puerta automática (`python3 paper/quality_gate.py --full`) encuentra omisiones e incoherencias. No sabe si una demostración es correcta ni si una frase promete demasiado. Eso se mira aquí, leyendo.

## Qué leer
- `git diff $(git log -1 --format=%H -- paper/review_stamp.json) -- paper/main.tex` da lo cambiado desde la última revisión. Si cambia un enunciado, una definición o una constante, relee también todo lo que lo usa (`grep` de su etiqueta).
- Con el argumento `todo`, el manuscrito entero.

## Con qué ojos
Informe de un referee que busca motivos para rechazar. Para cada resultado tocado:
1. **Enunciado.** ¿Hipótesis completas? ¿Cuantificadores en orden? ¿De qué dependen las constantes y los $o(1)$? Casos degenerados: $z_*$ en la rejilla, un solo nodo, hueco que se cierra, $\varepsilon\ge1$, $S$ acotado.
2. **Prueba.** Rehaz cada desigualdad con papel, no por parecido. Busca el paso que usa algo no demostrado. Si es barato, intenta refutarlo con números antes de creerlo.
3. **Novedad.** ¿Está en Grabovsky–Hovsepyan, Widom, Trefethen, Beckermann–Gryson, *Causal bootstrap*, Lehner, Donoho o Butucea–Tsybakov? «No lo hemos encontrado» no es «es nuevo».
4. **Lean.** ¿El enunciado de Lean dice lo mismo que el del texto? Compáralos línea a línea, no por el nombre.
5. **Experimentos.** ¿La frase dice más que los datos? ¿Se cuentan los casos en que el método pierde? ¿Es exploratorio y lo dice?
6. **Prosa.** Resumen e introducción se comprueban frase a frase contra los teoremas.

## Qué hacer con lo encontrado
- Cada hallazgo es una fila `| R2-nn | ... |` de `paper/REVIEWER_2_AUDIT.md`, también los que resultan infundados. Estados: `CORREGIDO`, `DECLARADO` (limitación escrita en el texto), `RECHAZADO` (con la razón), `AUTOR` (decisión humana, con su línea en `paper/SUBMISSION_CHECKLIST.md`). `ABIERTO` impide el push.
- Corrige en el manuscrito, en el código y en Lean, y después en `docs/`.
- No inventes citas ni declares leído lo que no se ha leído.

## Cierre
```bash
python3 paper/quality_gate.py --full
python3 paper/quality_gate.py --stamp-review "qué partes se han leído y con qué resultado"
```
Sella solo lo que de verdad se ha leído. El sello no sustituye a la lectura humana: la revisión la hace el mismo agente que escribió el texto.
