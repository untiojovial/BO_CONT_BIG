# SUBMISSION CHECKLIST — tareas reservadas al autor humano

Este archivo recoge lo que **solo** puede hacer el autor humano. Se irá completando en cada fase; la versión final
corresponde a la Fase 5.

## A. Datos y declaraciones
- [ ] Autores, afiliaciones, ORCID, autor de correspondencia.
- [ ] Declaración de uso de herramientas de IA (versiones y alcance), conforme a la política de la revista elegida.
- [ ] Financiación, agradecimientos y conflicto de intereses.
- [ ] Elección de revista (*CPAM*, *FoCM*; alternativas: *Constr. Approx.*, *CMP*, *Inverse Problems*) según la columna vertebral que fije la Fase 1.

## B. Licencias y relación con `BO_Big`
- [ ] Elegir la licencia de este repositorio (`LICENSE` no se ha creado a propósito).
- [ ] `BO_Big` no tiene licencia: decidir si se autoriza reutilizar código o pruebas Lean de `RheoOED` (hasta ahora no se ha reutilizado nada).
- [ ] Leer las definiciones de `docs/LEAN_STATUS.md` §3 y confirmar que los enunciados Lean dicen lo que el manuscrito afirma. El manuscrito debe precisar que las cotas inferiores no están formalizadas.
- [ ] Hacer público `BO_Big` (arXiv o depósito con DOI) antes de enviar este manuscrito, y declarar al editor el manuscrito relacionado.

## C. Lectura directa de originales marcados en la Fase 0 (`docs/PRIORITY_AUDIT.md`)
Pendientes de cotejo en original (V0):
- [ ] A. A. Gonchar (1969), problemas de Zolotarev para funciones racionales.
- [ ] «Stahl»: precisar el trabajo al que se refiere la especificación.
- [ ] N. I. Akhiezer; E. I. Zolotarev: referencias exactas.
- [ ] M. G. Krein, A. A. Nudel'man, *The Markov moment problem and extremal problems*.
- [ ] V. P. Potapov (1955); H. Dym (1989); B. Fritzsche, B. Kirstein (trabajos concretos por precisar).
- [ ] «Dyukarev–Choque Rivero (2024)»: **no localizado** (E-005); no citar sin verificar.
- [ ] C. A. Micchelli, T. J. Rivlin, *A survey of optimal recovery* (1977).
- [ ] Fuente clásica del criterio de resolubilidad de Pell–Abel (E-008).

Afirmaciones de contenido sobre trabajos verificados solo en metadatos o resumen (V1–V2), que deben comprobarse si
se usan en el manuscrito:
- [ ] Grabovsky–Hovsepyan, *SIAM J. Math. Anal.* 53 (2021): que la positividad no mejora el exponente.
- [ ] Brown–Grabovsky, *SIAM J. Math. Anal.* 56 (2024), texto completo: riesgo de anticipación para A1.
- [ ] Mattei–Milton–Putinar, *CPAM* 76 (2023): carácter no agudo de sus estimaciones.
- [ ] Trefethen, *JJIAM* 40 (2023): si trata datos discretos que se acumulan en un punto.
- [ ] DLR (Kaye–Chen–Parcollet 2022) e IR (Shinaoka et al. 2017): delimitar frente a cualquier resultado sobre $N_{\rm opt}$.
- [ ] Hansen–Lupo–Tantalo (2019): resolución frente a ruido en densidades suavizadas (B3).

## D. Búsquedas bibliográficas que el agente no puede hacer
- [ ] MathSciNet / zbMATH: «stability of analytic continuation from a sequence of points», «optimal recovery Matsubara»,
      «Nevanlinna–Pick interpolation noisy data error bound», «harmonic measure exponent positive measures multiply connected».

## Añadido en la Fase 1
- [ ] Consultar MathSciNet y zbMATH: «constrained equilibrium» + continuación analítica / datos de Matsubara; estabilidad logarítmica de funciones de Green térmicas.
- [ ] Leer en original la sección de datos ruidosos de Cuniberti–De Micheli–Viano (2001) y comprobar si contiene alguna tasa en $\varepsilon$.
- [ ] Verificar los datos bibliográficos de Rakhmanov, Dragnev–Saff y Beckermann–Kuijlaars antes de citarlos (pendiente de cotejo en original).

## Añadido en la Fase 2
- [ ] Lectura humana independiente de la demostración del Teorema 1 (`docs/THEORY.md` §1).
- [ ] Buscar en la literatura de Nevanlinna–Pick la fórmula del Teorema 1A (radio del disco de Weyl en el peor caso) y citar la fuente (pendiente de cotejo en original).
- [ ] Lectura humana independiente de `docs/THEORY.md` §2–§4.
- [ ] Búsqueda bibliográfica específica de los enunciados de `docs/PRIORITY_AUDIT.md` §8.

## Añadido en la Fase 4
- [ ] Decidir si se compara con programas publicados (MaxEnt, Nevanlinna, HLT). Aquí solo hay implementaciones propias mínimas; sin esa comparación el manuscrito no puede decir que supera a ningún programa.
- [ ] Valorar un caso con ruido gaussiano correlacionado y datos reales de Monte Carlo.
- [ ] Buscar y leer las fuentes originales de los métodos comparados (Backus–Gilbert, Tikhonov/Morozov, «Pick selection», proyección causal) antes de citarlas (pendiente de cotejo en original).
