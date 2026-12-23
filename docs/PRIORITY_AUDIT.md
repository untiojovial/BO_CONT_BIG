# PRIORITY AUDIT — Fase 0

Auditoría de prioridad científica de HERGLOTZ-OR frente a `BO_Big` y a la literatura. Fecha: 2026-12-23.

## 1. Método y niveles de verificación

Fuentes accesibles desde el entorno de trabajo: API de arXiv (metadatos, resúmenes, PDF), API de OpenAlex
(metadatos editoriales y DOI). **No accesibles:** MathSciNet, zbMATH, textos completos de revistas de pago,
originales en ruso. Por tanto ninguna afirmación de «no está en la literatura» es más fuerte que «no encontrado
en arXiv/OpenAlex con las búsquedas registradas».

| Nivel | Significado |
|---|---|
| V0 | No localizado o no verificado. **Pendiente de cotejo en original.** No citar hasta verificar. |
| V1 | Metadatos verificados en fuente primaria (título, autores, revista, volumen, páginas, DOI). |
| V2 | V1 + resumen leído. |
| V3 | V2 + texto leído parcialmente (se indica qué). |
| V4 | Leído íntegramente. |

Regla: cualquier afirmación sobre el **contenido** de un trabajo por debajo de V3 se marca «pendiente de cotejo
en original», y aparece también en `paper/SUBMISSION_CHECKLIST.md`.

## 2. Referencias de la especificación y añadidas

### 2.1 Upstream

| Ref. | Datos verificados | Nivel | Qué aporta (frontera) |
|---|---|---|---|
| `BO_Big` @ `89c74d7` | `paper/main.tex` (manuscrito para *Inverse Problems*, no publicado) | V4 | Caso escalar $g=1$: dualidad (T1), $\operatorname{sech}^2$ (T2), ley afín exacta hasta $\varepsilon^*$ (T4), patrón $\sin^2$ (L5, T6), universalidad (T10), relajación (T12), límite $\varepsilon^\gamma$ en el rayo con $\lceil M\log(1/\varepsilon)\rceil$ frecuencias (T13), Richardson (T14). Véase `docs/REUSE_AND_OVERLAP.md`. |

### 2.2 Continuación analítica, recuperación óptima, aproximación racional

| Ref. | Datos verificados | Nivel | Qué aporta / qué no |
|---|---|---|---|
| Grabovsky–Hovsepyan | *Comm. Pure Appl. Math.* 74(1) (2021) 140–171, doi:10.1002/cpa.21901, arXiv:1812.05715 | V2 | $H^2$ del semiplano superior, datos en una curva $\Gamma$: exponente explícito y maximizador si $\Gamma\subset\partial\mathbb H_+$; si $\Gamma\subset\mathbb H_+$, cota implícita y ley de potencia conjeturada. Datos **continuos**. |
| Grabovsky–Hovsepyan | *SIAM J. Math. Anal.* 53(6) (2021) 6993–7023, doi:10.1137/20m1369427, arXiv:2009.12441 | V2 | Extrapolación de permitividades (clase de tipo Herglotz). Según `BO_Big`, acotan el peor caso por una potencia y apoyan numéricamente el exponente exacto: pendiente de cotejo en original. |
| Grabovsky–Hovsepyan | *Inverse Problems* 36 (2020) 035001, doi:10.1088/1361-6420/ab5314, arXiv:1907.13325 | V2 | Leyes de potencia explícitas en espacios de Hilbert con núcleo reproductor, varias geometrías. |
| Hovsepyan | arXiv:2106.01471 (2021) | V3 (§1) | Espacio de Hilbert, conjunto **finito** de puntos: el error no tiende a 0 con $\varepsilon$ y la primera corrección es lineal en $\varepsilon$. **No** trata rejillas infinitas que se acumulan en un punto. |
| Brown–Grabovsky (**añadida**) | *SIAM J. Math. Anal.* 56(6) (2024) 7713–7747, doi:10.1137/24m1652325, arXiv:2401.15178 | V2 | Funciones completamente monótonas (transformadas de Laplace de medidas positivas): exponente explícito; el método «se adapta fácilmente» a otras transformadas integrales de medidas positivas. **Riesgo de anticipación alto para A1.** |
| Mattei–Milton–Putinar | *Comm. Pure Appl. Math.* 76(10) (2023) 2372–2409, doi:10.1002/cpa.22082, arXiv:2007.13964 | V1 | Problema extremal en compuestos bifásicos (según `BO_Big`: estimaciones explícitas no agudas; pendiente de cotejo). |
| Grabovsky | *SIAM J. Appl. Math.* 82(4) (2022) 1135–1166, doi:10.1137/21m1392279, arXiv:2101.02775 | V1 | Reconstrucción certificada de funciones de Stieltjes. |
| Demanet–Townsend | *Found. Comput. Math.* 19(2) (2019) 297–331, doi:10.1007/s10208-018-9384-1, arXiv:1605.09601 | V2 | Extrapolación estable desde rejilla equiespaciada en $[-1,1]$: exponente fraccionario explícito. |
| Beckermann–Townsend | *SIAM J. Matrix Anal. Appl.* 38(4) (2017) 1227–1248; SIGEST en *SIAM Rev.* 61(2) (2019) 319–344, doi:10.1137/19m1244433 | V2 | Números de Zolotarev y valores singulares de matrices de Pick/Cauchy/Löwner: rango $O(\log n\log(1/\varepsilon))$. |
| Trefethen (**añadida**) | *BIT* 60 (2020) 901–915, doi:10.1007/s10543-020-00802-7; *Japan J. Ind. Appl. Math.* 40 (2023) 1587–1636 | V2 / V1 | Mal condicionamiento de la continuación analítica cuantificado por tres círculos / medida armónica. |
| Widom | *Adv. Math.* 3(2) (1969) 127–232, doi:10.1016/0001-8708(69)90005-x | V1 | Polinomios extremales en sistemas de curvas (factores de Widom). |
| Gonchar–Rakhmanov | *Mat. Sb.* 1987; trad. *Math. USSR-Sb.* 62(2) (1989) 305–348, doi:10.1070/sm1989v062n02abeh003242 | V1 | Distribuciones de equilibrio y grado de aproximación racional. |
| Gonchar (1969), problemas de Zolotarev | — | V0 | Pendiente de cotejo en original. |
| Stahl | referencia no especificada en la especificación | V0 | Pendiente (precisar qué trabajo). |
| Akhiezer; Zolotarev | clásicos | V0 | Pendiente de cotejo en original. |
| Saff–Totik | *Logarithmic Potentials with External Fields*, Grundlehren 316 (1997; 2.ª ed. 2024), doi:10.1007/978-3-031-65133-5 | V1 | Teoría del potencial (referencia de textbook). |
| Bogatyrev–Gendron | *Compositio Math.* 161(7) (2025) 1483–1511, doi:10.1112/s0010437x25007158, arXiv:2306.00884 | V2 | Espacio de ecuaciones de Pell–Abel resolubles. Atribución del criterio clásico: véase E-008. |

### 2.3 Continuación de Matsubara, QCD en retículo, física de muchos cuerpos

| Ref. | Datos verificados | Nivel | Qué aporta / qué no |
|---|---|---|---|
| Fei–Yeh–Gull | *Phys. Rev. Lett.* 126 (2021) 056402, arXiv:2010.04572 | V1 | Continuación de Nevanlinna (algoritmo, datos sin ruido). |
| Fei–Yeh–Zgid–Gull | *Phys. Rev. B* 104 (2021) 165111 | V1 | Formalismo de Carathéodory, funciones **matriciales** (algoritmo). |
| Ying | *J. Comput. Phys.* 469 (2022) 111549, arXiv:2202.09719 | V2 | Algoritmo (interpolante + mapa conforme + Prony) para datos de Matsubara ruidosos y limitados. **Sin teoría minimax.** |
| Huang–Gull–Lin | *Phys. Rev. B* 107 (2023) 075151, arXiv:2210.04187 | V2 | Funciones de Herglotz–Nevanlinna **matriciales**: proyección, estimación de polos, relajación SDP. Algoritmo. |
| Bergamaschi–Jay–Oare | *Phys. Rev. D* 108 (2023) 074516, arXiv:2305.16190 | V3 (búsqueda en texto) | Cotas rigurosas **sin ruido** para densidades espectrales suavizadas vía el *Wertevorrat* (disco de Weyl) de Nevanlinna–Pick. Sin ley en $\varepsilon$. |
| Huang–Yue («BarRat») | *Phys. Rev. B* 111 (2025) 125139, arXiv:2412.18813 | V3 (búsqueda en texto) | Algoritmo baricéntrico/AAA. |
| Fields–Christ | *Phys. Rev. D* 113 (2026) 054502, arXiv:2510.12136 (E-001) | V3 (búsqueda en texto) | Propagación numérica de errores estadísticos en Nevanlinna–Pick; muestreo de la región Pick-consistente. Sin leyes minimax. |
| Abbott–Jay–Oare | arXiv:2602.11260 (2026, actas) | V3 (búsqueda en texto) | Revisión de Nevanlinna–Pick y momentos de Hamburger; convexidad del espacio de datos causales. |
| Kaye–Chen–Parcollet (**añadida**) | *Phys. Rev. B* 105 (2022) 235115, arXiv:2107.13094 | V2 | DLR: rango $O(\log(\beta\Lambda)\log(1/\varepsilon))$ para **representar** $G$ (problema directo). |
| Shinaoka et al. (**añadida**) | *Phys. Rev. B* 96 (2017) 035147 | V1 | Representación intermedia (IR). |
| Hansen–Lupo–Tantalo (**añadida**) | *Phys. Rev. D* 99 (2019) 094508, arXiv:1903.06476 | V2 | Densidades espectrales suavizadas desde correladores de retículo (Backus–Gilbert modificado). |

### 2.4 Momentos matriciales y recuperación óptima

| Ref. | Datos verificados | Nivel | Qué aporta |
|---|---|---|---|
| Krein–Nudel'man; Potapov; Dym; Fritzsche–Kirstein | clásicos / series de artículos | V0 | Teoría de momentos y Nevanlinna–Pick matricial. Pendiente de cotejo en original. |
| Dyukarev–Choque Rivero (2024) | no localizado (E-005) | V0 | No citar. Existe Choque-Rivero, arXiv:1610.05724 (2016). |
| Micchelli–Rivlin | *A survey of optimal recovery* (1977) | V0 | Pendiente de cotejo en original. |
| Donoho | *Ann. Statist.* 22(1) (1994) 238–270, doi:10.1214/aos/1176325367 | V1 | Optimalidad de reglas afines (caso gaussiano/convexo). |
| Ettehad–Foucart | *SIAM/ASA J. Uncertain. Quantif.* 9(4) (2021) 1438–1456, doi:10.1137/20m1328476 | V1 | Recuperación óptima computacional con errores de observación. |
| Creutzig–Wojtaszczyk (**añadida**) | *J. Complexity* 20(6) (2004) 807–820, doi:10.1016/j.jco.2004.05.003 | V1 | Algoritmos lineales vs. no lineales: marco de la pregunta C2.3. |

## 3. Frontera por pilar

**Pilar A (condensadores multibanda).** El mecanismo «exponente = medida armónica» es clásico para funciones
analíticas acotadas (dos constantes, tres círculos; Trefethen 2020) y está cuantificado de forma aguda en clases de
Hilbert por Grabovsky–Hovsepyan, y para transformadas de medidas positivas en casos concretos por `BO_Big` ($m=1$) y
por Brown–Grabovsky (2024, funciones completamente monótonas, que además anuncian que el método se adapta a otras
transformadas de medidas positivas). La compresión a $O(\log(1/\varepsilon))$ nodos es la contrapartida de la teoría de
Zolotarev/Gonchar para condensadores. **Abierto:** cota inferior aguda con medidas positivas y objetivo puntual en
dominios $(m+1)$-conexos, con control explícito de las constantes de Widom. Novedad incremental.

**Pilar B (Matsubara).** La literatura localizada es (i) algorítmica (Fei et al., Ying, Huang–Gull–Lin, BarRat), (ii) de
cotas **sin ruido** de tipo disco de Weyl (Bergamaschi–Jay–Oare; Abbott–Jay–Oare), (iii) numérica sobre propagación de
errores (Fields–Christ), o (iv) teoría de continuación desde **curvas** o desde **conjuntos finitos** (Grabovsky–Hovsepyan;
Hovsepyan 2021). **No se ha encontrado** ninguna ley minimax en $\varepsilon$ para la rejilla de Matsubara completa
(conjunto infinito, discreto, que se acumula solo en $\infty$), ni una caracterización minimax de $N_{\rm opt}(\varepsilon,\beta)$, ni una
ley exacta para $\eta_{\min}(\varepsilon,\beta)$. Hay que distinguir con cuidado $N_{\rm opt}$ del rango DLR/IR, que mide la
**representación** de $G$, no la **recuperación** de un funcional espectral.

**Pilar C (matricial).** C0 y C1 son elementales (Lema 0.4, Lema 0.1). C2.1 y C2.3 colapsan al caso escalar en el
modelo isótropo (K-001, K-002). La parte matricial genuina restante es C2.2 (soportes con proyecciones espectrales no
conmutativas) y, residualmente, $G_{12}$ solo en $\mathbb C_+$ y la normalización por traza. Los trabajos matriciales
localizados (Fei–Yeh–Zgid–Gull, Huang–Gull–Lin) son algorítmicos.

**Pilar D (Lean).** `BO_Big` ya formaliza el caso $m=1$ (dualidad, $\operatorname{sech}^2$, límite $\varepsilon^\gamma$ vía pasos de Landen,
porque Mathlib no tiene funciones elípticas de Jacobi). No hay contenido de prioridad; es verificación.

## 4. Clasificación de componentes

(a) conocido; (b) extensión directa con riesgo alto de anticipación; (c) genuinamente abierto y de alto impacto.

| Componente | Clase | Justificación | Riesgo de anticipación |
|---|---|---|---|
| A1: exponente $\gamma=$ medida armónica, $m\ge2$ | (b) | Dos constantes (clásico) + `BO_Big` $m=1$ + Brown–Grabovsky 2024 | Alto |
| A2: $\lceil M\log(1/\varepsilon)\rceil$ nodos, capacidad de condensador | (b) | Zolotarev/Gonchar; `BO_Big` $m=1$. Fórmula de la especificación corregida (E-003) | Alto |
| A: factores $C(g)$ de Widom para $m\ge2$ | técnico | Necesario para A1–A2; sin interés independiente | — |
| B, sin ruido y $N$ finito (disco de Weyl, $\operatorname{sech}^2$) | (a) | Nevanlinna–Pick clásico; Bergamaschi–Jay–Oare; `BO_Big` T2 vía Lema 0.3 | — |
| B1: ley exacta en $\varepsilon$, espectro acotado | **(c)** | No encontrada. Hipótesis H-B1 (§5) | Medio (folclore físico «solo cuentan las primeras frecuencias») |
| B1: $N_{\rm opt}(\varepsilon,\beta)$ | **(c)** | No encontrada; distinguir de DLR/IR | Medio |
| B2: ley exacta, espectro no acotado (QCD) | **(c)** | No encontrada. Hipótesis H-B2 | Medio |
| B3: límite de resolución $\eta_{\min}(\varepsilon,\beta)$ | (c)/(b) | Resolución logarítmica conocida cualitativamente (Backus–Gilbert, HLT); la ley exacta no | Medio-alto |
| C0: Colapso Escalar | (a) | Lema 0.4, cinco líneas (D-001) | — |
| C1: dualidad SDP/cónica | (a)/(b) | Lema 0.1 + Prop. 0.5; solo $S$ no compacto y traza piden trabajo técnico (D-002) | — |
| C2.1: acoplamiento fuera de la diagonal | **refutada** en el caso isótropo (K-002) | Residual: $G_{12}$ solo en $\mathbb C_+$ | — |
| C2.2: proyecciones no conmutativas, ángulo de Friedrichs | (c), impacto incierto | Única parte matricial genuina | Bajo |
| C2.3: brecha lineal/no lineal en $\|\cdot\|_{\rm op}$ | **refutada** en el caso isótropo (K-001) | Marco general: Creutzig–Wojtaszczyk 2004 | — |
| D: núcleo Lean | ingeniería | Sin contenido de prioridad | — |
| Exp. 1D: colisión 2D en $\mathbb C_+$ | (b) | Baja prioridad | — |

## 5. Hipótesis heurísticas que orientan la Fase 1 — todas `[CONJ]`

Ninguna de estas afirmaciones está demostrada. Se registran porque fijan qué debe falsar la Fase 1. Notación:
$L=\log(1/\varepsilon)$; $g(\cdot,\infty)$ función de Green de $\hat{\mathbb C}\setminus S_{\rm bg}$ con polo en $\infty$; ruido $\varepsilon$ en $|G(i\omega_k)|$.

**H-B1 (espectro acotado con brecha).** Para $S=\{r_0\}\cup S_{\rm bg}$ compacto y la rejilla de Matsubara completa,
$$\log\frac1{\Delta_\varepsilon(\Omega_\beta)}=\bigl(g(r_0,\infty)+o(1)\bigr)\,\frac{L}{\log L},\qquad N_{\rm opt}\sim\frac{L}{2\log L},$$
con $\beta$ solo en términos de orden inferior. *Esbozo ($m=1$; dos bandas simétricas por la reducción $u=r^2$):*
(i) el par extremal sin ruido de `BO_Big` para los $n$ primeros nodos da $\Delta_0=\operatorname{sech}^2\sum_{k<n}h(\omega_k)=e^{-2ng(r_0,\infty)+O(1)}$ (E-007);
(ii) sus lecturas en los nodos restantes difieren en $\prod_{l<n}|\text{factor de Blaschke}|\asymp\prod_l(C/\omega_l)^2=e^{-2n\log n+O(n)}$, porque
las imágenes $s(i\omega_l)$ se acumulan en $s(\infty)$ a velocidad $1/\omega_l$; (iii) recíprocamente, una regla afín sobre $n$ nodos
amplifica el ruido por $e^{2n\log n+O(n)}$ (fórmula (gamma) de `BO_Big`). El equilibrio $n\log n\approx L/2$ da la ley, con la
misma constante desde ambos lados. *Consecuencia si es cierta:* en una rejilla discreta **no hay ley de Hölder** $\varepsilon^\gamma$ para
espectros acotados (la rejilla tiene medida armónica nula), en contraste con el rayo continuo (Teorema 13 de `BO_Big`).
Las correcciones son $O(\log\log L/\log L)$: la verificación numérica exige 50–100 dígitos, $\varepsilon$ hasta $10^{-100}$ o menos y
ajustes con términos subdominantes explícitos.

**H-B2 (espectro no acotado, $S=\{0\}\cup[a,\infty)$).** Por el Lema 0.2(ii), toda cota inferior de B1 con $b$ finito vale aquí, de
modo que (si H-B1(i)–(ii) es correcto) $\log(1/\Delta)=o(L/\log L)$. Optimizando el truncamiento $b\asymp\omega_n$ (solo los nodos por
encima de $b$ producen supresión factorial; los de debajo aportan $\sum h\asymp\sqrt{a\beta n_b}$, E-004):
$$\log\frac1{\Delta_\varepsilon(\Omega_\beta)}\asymp\sqrt{a\beta\,L},\qquad N_{\rm opt}\asymp L .$$
Ley sub-Hölder con $\alpha=\tfrac12$. Solo la cota inferior tiene esbozo.

**H-B3 (densidad suavizada, sin brecha, $S\subset[-W,W]$).** Con $z_*=E_0+i\eta$,
$\log(1/\Delta)\approx g_{\hat{\mathbb C}\setminus[-W,W]}(z_*,\infty)\,L/\log L$ y $g(E_0+i\eta,\infty)=\eta/\sqrt{W^2-E_0^2}+O(\eta^2)$, de donde
$$\eta_{\min}(\varepsilon)\approx\sqrt{W^2-E_0^2}\ \log(1/\delta)\ \frac{\log\log(1/\varepsilon)}{\log(1/\varepsilon)}$$
para una tolerancia fija $\delta$, independiente de $\beta$ a primer orden. Para $S$ no acotado, el análogo de H-B2.

**H-A1 / H-A2.** Como en la especificación, con las precisiones E-003 (constante $M=1/(2\log R)$) y E-006 ($\Omega\subset\mathbb C$
compacto, o peso explícito del ruido si $\infty\in\Omega$).

**Coherencia A+B.** Si H-B1–H-B3 son ciertas, el artículo tiene una tesis única: *datos continuos dan leyes de Hölder con
exponente = medida armónica (Pilar A); datos de Matsubara dan leyes sub-Hölder cuyas constantes son funciones de Green
en $\infty$ (Pilar B)*. La jerarquía rayo $\gg$ Matsubara acotado $\gg$ Matsubara no acotado es comprobable numéricamente.

## 6. Dictamen de la Fase 0

1. **Entregables cerrados:** `upstream/BO_BIG_MANIFEST.json` (123 archivos con SHA-256, 21 consultados, 0 reutilizados,
   verificable con `upstream/bo_big_manifest.py`), `docs/REUSE_AND_OVERLAP.md`, este documento. Complementos: `docs/THEORY.md` §0
   (seis resultados `[DEM]` elementales), `docs/ERRATA_AND_KILLS.md` (9 erratas, 2 kills, 2 delimitaciones),
   `paper/SUBMISSION_CHECKLIST.md`.
2. **Erratas que afectan a enunciados:** E-003 (fórmula de capacidad invertida en A2), E-006 (A1 con $\infty\in\Omega$),
   E-007 (B1: $h(\omega_k)\not\to0$). Las demás son bibliográficas.
3. **Columna vertebral provisional** (la decisión vinculante es el Go/No-Go de la Fase 1): **Pilar B** como núcleo de novedad
   (clase (c)), apoyado en la teoría del potencial del **Pilar A** (clase (b)) para las constantes, y un núcleo Lean (Pilar D).
   El **Pilar C** queda reducido a C2.2; salvo que la Fase 1 encuentre una ley aguda en el ángulo de Friedrichs, se reserva para
   un segundo artículo, como prevé el criterio táctico de la especificación.
4. **Prioridad de experimentos en la Fase 1:** 1B (falsar H-B1, H-B2, H-B3 y la jerarquía) → 1A (verificar E-003 y la
   identificación de $\gamma$ de E-006 a $\ge30$ dígitos; $m=2,3$) → 1C restringido a C2.2 y a $G_{12}$ solo en $\mathbb C_+$ → 1D.
5. **Riesgos:** (i) la cota superior de H-B1 exige controlar el umbral afín $\varepsilon^*$ uniformemente cuando $n\to\infty$; (ii) la
   convergencia lenta $O(\log\log L/\log L)$ dificulta la evidencia numérica; (iii) riesgo de anticipación en A1 por
   Brown–Grabovsky 2024 y la escuela de Grabovsky–Hovsepyan; (iv) `BO_Big` no está publicado y no tiene licencia: el
   manuscrito nuevo depende de que esté disponible públicamente (véase `paper/SUBMISSION_CHECKLIST.md`).
6. **Pendiente de cotejo en original:** todas las entradas V0 y las afirmaciones de contenido sobre entradas V1 (lista en
   `paper/SUBMISSION_CHECKLIST.md`).

**Fase 0: CERRADA.** Se puede pasar a la Fase 1.

## 7. Actualización de la Fase 1 (2026-12-23)

**Niveles de verificación.** Se han leído completos los resúmenes de arXiv:2009.12441, 1907.13325, 2306.00884, 2107.13094, 1903.06476 y 2210.04187; sus etiquetas V2 quedan justificadas (antes estaban sobreestimadas:
solo se habían visto en parte). «V3 (búsqueda en texto)» significa búsqueda por palabras en el PDF, **no** lectura.

**Búsquedas nuevas** (API de arXiv con código HTTP 200 comprobado, y buscador web): combinaciones de *Matsubara*, *analytic continuation*, *harmonic measure*, *optimal recovery*, *constrained equilibrium*, *ill-posed*,
*imaginary time*, *resolution*, *equispaced*, *smeared*. No aparece ni el principio de equilibrio con restricción para datos de Matsubara ni un exponente en $\varepsilon$ para la rejilla completa. Varias
consultas dieron cero resultados, y MathSciNet y zbMATH no se han consultado: esto es «no encontrado», no una prueba de novedad.

| Trabajo | Nivel | Relación |
|---|---|---|
| P. Zhu, arXiv:2605.10545 (2026) | V3 (búsqueda en texto) | Corte heurístico $E_c\sim\tau^{-1}\log(1/\varepsilon)$ por la condición de Picard. Sin teorema minimax ni exponente. **Citar:** nuestro $\omega_*=2L/\beta$ tiene la misma forma. |
| G. Cuniberti, E. De Micheli, G. A. Viano, *Comm. Math. Phys.* 216 (2001) 59–83, arXiv:cond-mat/0109175 | V3 (búsqueda en texto) | Reconstrucción con polinomios de Pollaczek; trata datos finitos y ruidosos y prueba convergencia. No se ha visto una tasa en $\varepsilon$: **leer la sección de ruido antes de enviar.** |
| R. Abbott, W. I. Jay, P. R. Oare, arXiv:2508.01377 (2025) | V3 (búsqueda en texto) | Cotas matriciales (Kovalishina) para densidades suavizadas, sin ruido. Sin ley en $\varepsilon$. |
| T. Chuna et al., arXiv:2511.06915 (2025) | V2 | Límite sin ruido del método de máxima entropía. Sin cota minimax. |
| R. B. Platte, L. N. Trefethen, A. B. J. Kuijlaars, *SIAM Rev.* 53(2) (2011) 308–318 | V1 | Imposibilidad de aproximación rápida y estable con muestras equiespaciadas: antecedente conceptual de que la densidad finita de la rejilla cambia la ley. |
| Rakhmanov; Dragnev–Saff | V0 | Equilibrio con restricción (polinomios ortogonales discretos). Datos bibliográficos por verificar. |
| Beckermann–Kuijlaars | V0 | Equilibrio con restricción y convergencia superlineal de gradiente conjugado. Datos por verificar. |

---

## 8. Actualización de la Fase 2

No se han hecho búsquedas nuevas en la Fase 2. Lo que sigue es lo que habría que contrastar antes de afirmar novedad; nada está cotejado todavía.

| Enunciado de `docs/THEORY.md` | Antecedente que hay que cotejar | Estado |
|---|---|---|
| 1A (valor sin ruido $=$ producto de Blaschke) | Disco de Weyl / Nevanlinna–Pick; Schwarz–Pick | probablemente conocido; no se reivindica |
| Lemas 1.5 y 3.1 (equilibrio con restricción) | Rakhmanov; Dragnev–Saff; Beckermann–Kuijlaars | la teoría es conocida; pendiente de saber si estas densidades aparecen |
| 1F, 3B, 3C (leyes para la rejilla de Matsubara completa) | Cuniberti–De Micheli–Viano 2001 (sección de ruido) | no encontrada en las búsquedas de la Fase 1; pendiente de lectura íntegra |
| 2(a) (exponente $\varepsilon^\gamma$) | dos constantes; Trefethen; Demanet–Townsend; `BO_Big` Teorema 13 | exponente conocido; se propone el orden exacto multibanda |
| 2(c) (recuento $\frac L{2V}+O(1)$, necesario para todo diseño) | `BO_Big` 13(iii) da una cota inferior menor | pendiente de búsqueda específica |
| Lema 2.4 (regla racional sin ceros parásitos) | Widom 1969; Gonchar–Rakhmanov–Stahl; Bogatyrev | pendiente de búsqueda específica |

## 9. Actualización de la Fase 5 (2026-12-23)

**Alcance.** Búsquedas en arXiv y OpenAlex, y resúmenes o búsqueda de palabras en el texto cuando estaba disponible. MathSciNet y zbMATH siguen sin consultar. Cada entrada de `paper/references.bib` lleva `x-status`: `metadata` (existencia y datos comprobados), `abstract` (resumen leído) o `text` (texto consultado, no
necesariamente entero). Son 57 entradas y 52 no pasan de metadatos o resumen: **hay que leerlas antes de enviar.**

| Trabajo | Clave en la bibliografía | Relación con este trabajo |
|---|---|---|
| R. Abbott, S. Fields, W. I. Jay, P. R. Oare, M. Saccardi, *Causal bootstrap* | `CausalBootstrap` | **La más próxima.** Intervalos óptimos para densidades suavizadas por optimización convexa y dualidad de Lagrange, con ruido correlacionado y núcleos generales. En la búsqueda de texto no aparece cómo dependen del ruido, de $\beta,\eta$ ni del número de frecuencias |
| C. Lehner, arXiv:2611.24374 | `Lehner` | Convierte esos intervalos en errores con significado estadístico. Misma delimitación |
| B. Beckermann, A. Gryson | `BeckermannGryson` | Funciones racionales extremales en conjuntos discretos simétricos: antecedente directo del equilibrio con restricción |
| Rakhmanov; P. Dragnev, E. Saff; B. Beckermann, A. Kuijlaars | `Rakhmanov`, `DragnevSaff`, `BeckermannKuijlaars` | Datos bibliográficos verificados (V0 → V1). Origen del mecanismo; no se usa ningún teorema general suyo |
| K. Miller (1970) | `MillerPoles` | Continuación estabilizada con cota previa: antecedente clásico |
| M. Bertero, P. Boccacci, E. R. Pike (1982) | `BerteroBoccacciPike` | Resolución de la transformada de Laplace con ruido, por valores singulares: antecedente de la ley de resolución |
| J. Fan (1991); C. Butucea, A. Tsybakov (2008); L. Cavalier et al. (2004) | `Fan`, `ButuceaTsybakov`, `CavalierGolubevLepskiTsybakov` | Tasas logarítmicas y constantes exactas en problemas muy mal puestos. **Obligan a no presentar la tasa logarítmica como novedad en sí** |
| D. Donoho (1994) | `Donoho` | Reglas afines casi minimax con ruido gaussiano. Resumen comprobado |

**Dictamen de prioridad.** Lo que el manuscrito reclama: el límite exacto y sus extensiones (Teorema 1.1), el orden exacto y el recuento necesario con varias bandas (Teorema 1.2) y las tres leyes de la rejilla (Teorema 1.3). No reclama el exponente $\gamma$, la dualidad, la ley de ruido pequeño, el valor sin ruido
ni el mecanismo del equilibrio con restricción. «Nuevo» significa «no encontrado en arXiv ni OpenAlex hasta diciembre de 2026».
