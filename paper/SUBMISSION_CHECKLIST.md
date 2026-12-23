# SUBMISSION CHECKLIST: tareas reservadas al autor humano

Lo que **solo** puede hacer el autor. Mientras quede una casilla abierta, `python3 paper/quality_gate.py --submit` falla. Marca `[x]` lo hecho; si decides no hacer algo, márcalo y escribe la razón.

## 1. Imprescindible antes de enviar

### Las demostraciones
Las ha escrito y revisado el mismo agente de IA. Quien firme responde de ellas.
- [ ] Leer las pruebas que **no** están en Lean, por este orden: Teorema 1.2 (§4), Teorema 1.3 (§5), Teorema 1.1(a)–(f) (§3.4–§3.7), Proposiciones 6.1, 6.2 y A.2. Si es posible, que lo haga también alguien ajeno.
- [ ] Leer las definiciones del apéndice B y de `docs/LEAN_STATUS.md` §3, y confirmar que los enunciados de Lean dicen lo que dice el manuscrito.

### Las fuentes
- [ ] Leer las referencias marcadas `metadata` o `abstract` en `paper/references.bib` (52 de 57), al menos en lo que el manuscrito afirma de ellas (§1.3). Primero las que pueden afectar a la novedad:
  *Causal bootstrap* (Abbott et al.) · Lehner arXiv:2611.24374 · Grabovsky–Hovsepyan (CPAM 2021, SIMA 2021) · Brown–Grabovsky (2024) · Hovsepyan arXiv:2106.01471 · Beckermann–Gryson (2010) · Cuniberti–De Micheli–Viano (2001), sección de ruido · Butucea–Tsybakov I y II · Donoho (1994) · Widom (1969).
- [ ] Buscar en MathSciNet y zbMATH, que el agente no pudo consultar: «analytic continuation Matsubara stability», «optimal recovery» + «Cauchy transform», «Nevanlinna–Pick noisy data error», «constrained equilibrium» + «analytic continuation», «harmonic measure» + «optimal recovery».
- [ ] Buscar una fuente para el Teorema 3.3 (radio del disco de Weyl en el peor caso) y citarla si existe.

### El trabajo compañero `BO_Big`
- [ ] Publicarlo antes (arXiv o depósito con DOI), actualizar la entrada `BOBig` de la bibliografía y comunicarlo al editor.
- [ ] Ponerle licencia. No se ha copiado nada de él.

### Datos y declaraciones
- [ ] Nombres, afiliaciones, correo y ORCID (huecos en rojo del manuscrito).
- [ ] Declaración de uso de IA según la política de la revista: demostraciones, código, formalización, texto y revisión simulada se hicieron con un agente de IA.
- [ ] Financiación, agradecimientos y conflictos de interés.
- [ ] Licencia de este repositorio: no hay archivo `LICENSE` a propósito.
- [ ] Identificador permanente para código y datos (por ejemplo, Zenodo) y su mención en el texto.

## 2. Decisiones
- [ ] **Título.** El actual viene de la especificación y promete algo más de lo que hay: la parte «no conmutativa» son proposiciones breves. Alternativa: *Sharp limits for analytic continuation from Matsubara frequencies: constrained equilibrium and optimal recovery of spectral measures*.
- [ ] **Revista.** *Foundations of Computational Mathematics* encaja con la mezcla de teoría, recuperación óptima y Lean; *Constructive Approximation*, si se pone el acento en el equilibrio con restricción; *Inverse Problems*, si se pone en la aplicación. *CPAM* es la opción más arriesgada por alcance. Es una opinión, no un pronóstico.
- [ ] **Experimentos.** Decidir si se añade una comparación con programas publicados (MaxEnt, Nevanlinna, HLT) o con datos de Monte Carlo con covarianza. Sin ella el texto no afirma superar a nadie, y así está escrito.
- [ ] **Extensión.** Si la revista pide un solo tema, la parte matricial (§6, §7.5 y Proposición A.2) es lo primero que se puede quitar.

## 3. El día del envío
- [ ] Compilar con la plantilla de la revista y comprobar el límite de páginas (ahora son 27).
- [ ] `python3 paper/quality_gate.py --submit` sin fallos.

## 4. Fuentes de la Fase 0 que el manuscrito no cita
Quedan como «pendiente de cotejo en original» en `docs/PRIORITY_AUDIT.md`. No hacen falta para enviar, pero no se deben citar sin leerlas: Gonchar (1969); el trabajo de Stahl al que alude la especificación; Akhiezer y Zolotarev; Krein–Nudel'man; Potapov (1955); Dym (1989); Fritzsche–Kirstein; «Dyukarev–Choque Rivero (2024)», que no se localizó (E-005).
