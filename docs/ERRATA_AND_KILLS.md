# ERRATA AND KILLS

Registro de (i) errores o imprecisiones detectados en la especificación `HERGLOTZ_OR_PROMPT` y en las
referencias, y (ii) conjeturas o preguntas refutadas, trivializadas o acotadas («kills»), con el
enunciado correcto que las reemplaza. Regla 2 de la especificación: falsar antes de demostrar.

Formato: identificador, fase, estado, enunciado original, diagnóstico, enunciado correcto.

---

## Erratas de la especificación y de las citas (Fase 0)

### E-001 — Fecha y autoría de arXiv:2510.12136 · Fase 0 · corregido
* **Original:** «muestreos de Pick con incertidumbre (`arXiv:2510.12136`, jun 2026)».
* **Diagnóstico:** el identificador 2510 corresponde a octubre de 2025. Verificado en la API de arXiv y en OpenAlex:
  S. Fields, N. H. Christ, *Nevanlinna–Pick interpolation from uncertain data*, arXiv:2510.12136 (v1 14-10-2025,
  v3 11-06-2026), publicado en *Phys. Rev. D* **113** (2026) 054502, doi:10.1103/brwx-k3xf. «jun 2026» es la fecha de la v3.
* **Correcto:** citar como «Fields y Christ, Phys. Rev. D 113 (2026) 054502; arXiv:2510.12136».

### E-002 — Listas de autores y datos bibliográficos incompletos · Fase 0 · corregido
* «Fei–Yeh–Gull (PRB 2021)» → J. Fei, C.-N. Yeh, **D. Zgid**, E. Gull, *Phys. Rev. B* 104 (2021) 165111 (formalismo de Carathéodory, matricial).
  El PRL es Fei, Yeh, Gull, *Phys. Rev. Lett.* 126 (2021) 056402.
* «Bogatyrev (Compositio Math. 2025)» → A. B. Bogatyrev, **Q. Gendron**, *The space of solvable Pell–Abel equations*,
  *Compositio Math.* 161(7) (2025) 1483–1511, doi:10.1112/s0010437x25007158 (arXiv:2306.00884).
* «Bergamaschi et al. (PRD 2023)» → T. Bergamaschi, W. I. Jay, P. R. Oare, *Hadronic structure, conformal maps, and analytic
  continuation*, *Phys. Rev. D* 108 (2023) 074516 (arXiv:2305.16190).
* «BarRat (PRB 2025)» → L. Huang, C. Yue, *Barycentric rational function approximation made simple…*, *Phys. Rev. B* 111 (2025)
  125139 (arXiv:2412.18813); el nombre «BarRat» figura en el texto (verificado en el PDF).
* «Beckermann & Townsend (SIAM Review 2019)» → *SIAM Review* 61(2) (2019) 319–344 es la versión SIGEST de
  *SIAM J. Matrix Anal. Appl.* 38(4) (2017) 1227–1248 (arXiv:1609.09494). Citar la original y, si se quiere, la SIGEST.

### E-003 — Fórmula de capacidad del Teorema candidato A2 invertida · Fase 0 · corregido (normalización por fijar en Fase 1)
* **Original:** «$n=\lceil M(\Omega,S)\log(1/\varepsilon)\rceil$, donde $M(\Omega,S)^{-1}=2\pi\,\mathrm{cap}(S_{\rm bg},\Omega)$».
* **Diagnóstico.** En `BO_Big` (Teorema 13 y su prueba) $M=K(1-\lambda)/(2\pi K(\lambda))$ y $q=e^{-n/M}$ con $N=2n$ ceros. La variable
  $t$ de `BO_Big` lleva el dominio de condensador $\hat{\mathbb C}\setminus([a,b]\cup\Omega)$ de forma conforme (1 a 1) al anillo
  $\{|t|<1\}\setminus[-\varrho,\varrho]$, cuyo módulo es $\log R=\tfrac\pi4K'(\varrho^2)/K(\varrho^2)$ (anillo de Grötzsch
  $\mathbb D\setminus[0,\varrho^2]$, de módulo $\tfrac\pi2K'/K$, recubierto dos veces por $t\mapsto t^2$). Las dos transformaciones de
  Landen de `BO_Big` dan $\log R=\pi K(\lambda)/K(1-\lambda)$, luego
  $$M=\frac1{2\log R}.$$
  La capacidad de condensador es **inversamente** proporcional a $\log R$ (con la normalización de Gonchar,
  $\mathrm{cap}=1/\log R$ y $\lim Z_N^{1/N}=e^{-1/\mathrm{cap}}$). La fórmula de la especificación hace $M^{-1}$ proporcional a la
  capacidad, es decir, pide **más** frecuencias cuanto **más** separadas están las placas: dependencia invertida.
* **Correcto:** $M(\Omega,S)=\dfrac1{2\log R(\Omega,S)}=\dfrac{\mathrm{cap}(S_{\rm bg},\Omega)}2$ con $\mathrm{cap}=1/\log R$ (o la expresión equivalente en la
  normalización que se elija), donde $R$ es el módulo conforme del dominio doblemente conexo (caso $m=1$). Para $m\ge2$ el
  dominio es $(m+1)$-conexo y la constante deberá definirse vía la capacidad de condensador generalizada; se fijará en la Fase 1
  y se comprobará numéricamente contra el caso $m=1$ de `BO_Big`. Etiqueta de la corrección: derivación a partir de
  `BO_Big` y del módulo de Grötzsch (`[CONOCIDO]`); la identidad $M=1/(2\log R)$ y la relación de Landen
  $\lambda=((1-\varrho)/(1+\varrho))^4$ de `BO_Big` están comprobadas `[NUM]` a 40 dígitos en cuatro configuraciones
  (`experiments/phase0/check_E003.py`, `results/phase0_E003.json`; diferencia relativa $<10^{-30}$).

### E-004 — Constante en la suma de Blaschke del régimen B2 · Fase 0 · corregido
* **Original:** «$\sum_{k=0}^{N-1}h(\omega_k)\approx\sqrt{\beta(E_{\rm th}-E_0)N}$».
* **Diagnóstico.** Con $b=\infty$, `BO_Big` (Corolario 3(b)) da $h(\omega)\sim\sqrt{2a/\omega}$, $a=E_{\rm th}-E_0$. Con
  $\omega_k=(2k+1)\pi/\beta$, $\sum_{k<N}(2k+1)^{-1/2}\sim\sqrt{2N}$, luego $\sum_{k<N}h(\omega_k)\sim\frac2{\sqrt\pi}\sqrt{a\beta N}$.
  (Si $E_0\neq0$ los nodos son $z_k=i\omega_k-E_0$; la asintótica no cambia.)
* **Correcto:** $\sum_{k<N}h(\omega_k)=\bigl(2/\sqrt\pi+o(1)\bigr)\sqrt{a\beta N}$, y por tanto $\Delta_0(W_N)\approx4\exp(-4\sqrt{a\beta N/\pi})$.

### E-005 — «Dyukarev–Choque Rivero (2024)» no localizado · Fase 0 · pendiente
* No se ha encontrado en arXiv ni en OpenAlex un trabajo de Dyukarev y Choque Rivero de 2024 sobre la matriz resolvente del
  problema de momentos de Hausdorff matricial. Existe A. E. Choque-Rivero, *The resolvent matrix of the truncated Hausdorff matrix
  moment problem via new Dyukarev–Stieltjes parameters…*, arXiv:1610.05724 (2016).
* **Acción:** no citar la referencia de 2024 hasta verificarla en el original. Anotado en `paper/SUBMISSION_CHECKLIST.md`.

### E-006 — Teorema candidato A1: nodos que contienen $\infty$ y normalización del ruido · Fase 0 · precisión necesaria
* **Original:** consistencia de A1 con el Teorema 13 de `BO_Big` cuando $\Omega=[i\omega_{\min},i\infty)\cup(-i\infty,-i\omega_{\min}]$.
* **Diagnóstico.** `BO_Big` mide $i\omega G(i\omega)$ (salvo conjugación) con error por componentes; esta especificación mide
  $G(z)$ con error en módulo. Sobre bandas acotadas ambos modelos son equivalentes (Lema 0.3 de `docs/THEORY.md`), pero en un $\Omega$
  que contiene $\infty$ el ruido relativo crece como $|z|$ y **solo la cota inferior** del Teorema 13 se transfiere. Además,
  `BO_Big` identifica $\gamma$ con una medida armónica solo como observación (§7, párrafo posterior a la prueba), no como teorema.
* **Correcto:** enunciar A1 (a) con $\Omega\subset\mathbb C$ compacto, o (b) con el peso explícito del ruido. Que el exponente sea
  la medida armónica en la normalización de Cauchy cuando $\infty\in\Omega$ queda como `[CONJ]` (argumento heurístico: el peso
  $\log|z|$ es integrable respecto de la medida armónica cerca de $\infty$). Verificar `[NUM]` en el Exp. 1A.

### E-007 — Atribución «Carlson/Blaschke» en el régimen B1 · Fase 0 · corregido
* **Original:** «Sin ruido $\Delta_0(\Omega_\beta)=0$ (Carlson/Blaschke)», con nodos que «se acumulan como $1/k$».
* **Diagnóstico.** En B1 ($S$ acotado) $\infty$ es punto interior y $\Delta_0(\Omega_\beta)=0$ es el teorema de identidad. El teorema de
  Carlson (funciones enteras de tipo exponencial que se anulan en los enteros) no es la herramienta. Además $h(\omega_k)$ **no**
  decae: $h(\omega_k)\to g_{\hat{\mathbb C}\setminus S_{\rm bg}}(r_0,\infty)>0$ (en `BO_Big`, $h(\infty)=\operatorname{arcosh}\frac{a+b}{b-a}$, con
  $h(\omega)-h(\infty)=O(\omega^{-2})$). Lo que se acumula como $1/k$ es la coordenada local $1/(i\omega_k)$. En B2 ($\infty\in S$) sí
  hay divergencia tipo Blaschke, $\sum h\asymp\sqrt N$ (E-004).
* **Correcto:** B1: identidad; $\sum_{k<N}h(\omega_k)=N\,g(r_0,\infty)+O(1)$. B2: divergencia $\asymp\sqrt N$.

### E-008 — Atribución del criterio de Pell–Abel · Fase 0 · pendiente de cotejo
* **Original:** «un producto de Blaschke extremal periódico exacto (ecuación de Pell–Abel) solo existe cuando las medidas
  armónicas de las bandas son racionales (Bogatyrev, Compositio Math. 2025)».
* **Diagnóstico.** El criterio de resolubilidad de la ecuación de Pell–Abel en términos de masas de equilibrio racionales de las
  bandas es clásico (tradición Abel–Chebyshev–Akhiezer; también en trabajos de Peherstorfer y de Totik sobre imágenes inversas
  polinómicas). Bogatyrev y Gendron (2025) estudian **el espacio** de ecuaciones resolubles. Además, para condensadores (polos en
  $\Omega$) la condición relevante involucra las medidas armónicas del condensador, no las del espectro solo.
* **Acción:** atribuir el criterio a la fuente clásica tras leerla; citar a Bogatyrev–Gendron por lo que efectivamente prueban.
  Fuentes clásicas: `pendiente de cotejo en original`.

### E-009 — Omisiones bibliográficas relevantes · Fase 0 · añadido a `docs/PRIORITY_AUDIT.md`
Trabajos no mencionados en la especificación que tocan la frontera y deben discutirse:
* H. J. Brown, Y. Grabovsky, *On feasibility of extrapolation of completely monotone functions*, *SIAM J. Math. Anal.* 56(6) (2024)
  7713–7747 (arXiv:2401.15178): exponente explícito para transformadas de Laplace de medidas positivas; afecta también a `BO_Big`.
* L. N. Trefethen, *Quantifying the ill-conditioning of analytic continuation*, *BIT* 60 (2020) 901–915, y *Numerical analytic
  continuation*, *Japan J. Ind. Appl. Math.* 40 (2023) 1587–1636.
* J. Kaye, K. Chen, O. Parcollet, *Discrete Lehmann representation…*, *Phys. Rev. B* 105 (2022) 235115; H. Shinaoka et al.,
  *Phys. Rev. B* 96 (2017) 035147 (representación intermedia): rango $O(\log(\beta\Lambda)\log(1/\varepsilon))$ para **representar** $G$,
  relevante para cualquier afirmación sobre $N_{\rm opt}(\varepsilon,\beta)$.
* M. Hansen, A. Lupo, N. Tantalo, *Phys. Rev. D* 99 (2019) 094508: densidades espectrales suavizadas en QCD en retículo (B3).
* J. Creutzig, P. Wojtaszczyk, *Linear vs. nonlinear algorithms for linear problems*, *J. Complexity* 20 (2004) 807–820: marco
  general de la pregunta C2.3.

---

## Kills y delimitaciones (Fase 0)

### K-001 — C2.3 «brecha lineal vs. no lineal en norma de operador» · Fase 0 · **refutada en el caso isótropo**
* **Original (C2.3):** puesto que $(H_d,\|\cdot\|_{\rm op})$ no es 1-inyectivo para $d\ge2$, comprobar si hay brecha estricta entre el radio
  de Chebyshev y la mejor regla matricial afín para $Z=\Sigma(\{r_0\})$.
* **Resultado:** `[DEM]` Proposición 0.5 de `docs/THEORY.md`. Con $\Sigma(S)=I_d$, soporte común y ruido en cualquier norma de
  Schatten, el error minimax en norma de operador es exactamente el escalar $\Delta^{\rm s}_\varepsilon/2$ y lo alcanza (en el límite) la
  regla escalar óptima tensorizada $\hat Z=cI+\sum_j\frac12(\gamma_jY_j+\bar\gamma_jY_j^*)$. **No hay brecha.** La no 1-inyectividad es
  irrelevante porque el problema es invariante por conjugación unitaria.
* **Enunciado que sobrevive:** la brecha solo puede existir si se rompe la isotropía: soportes con proyecciones espectrales no
  conmutativas (C2.2), normalización $\operatorname{tr}\Sigma(S)=1$, o normas distintas en datos y objetivo. Se estudiará solo dentro de C2.2.

### K-002 — C2.1 «ganancia de medir la matriz completa para $\operatorname{Re}\Sigma_{12}(\{r_0\})$» · Fase 0 · **refutada en el caso isótropo**
* **Original (C2.1):** cuantificar la ganancia exacta de medir $G(z_j)$ completa frente a solo $G_{12}(z_j)$ bajo $\Sigma(S)=I_d$.
* **Resultado:** `[DEM]` Proposición 0.6. Con la matriz completa, o con $G_{12}$ en un conjunto simétrico por conjugación, el
  minimax es exactamente $\Delta^{\rm s}_\varepsilon/2$, igual que para una entrada diagonal. **Ganancia nula**; la restricción de Schur
  $|\Sigma_{12}|^2\le\Sigma_{11}\Sigma_{22}$ no mejora nada en el peor caso.
* **Enunciado que sobrevive:** solo $G_{12}$ en frecuencias de Matsubara **positivas** ($W\subset\mathbb C_+$, sin $G_{21}$). Allí la cota
  inferior $\Delta^{\rm s}_\varepsilon/2$ se mantiene y la superior queda abierta. Es una pregunta estrecha y de impacto limitado.

### D-001 — C0 «Lema de Colapso Escalar» · Fase 0 · delimitación
* **Resultado:** `[DEM]` Lema 0.4. La prueba ocupa cinco líneas y vale para toda norma de Schatten. Es una delimitación honesta,
  como pide la especificación, y no puede figurar como teorema principal: será un lema del manuscrito.

### D-002 — C1 «dualidad SDP/cónica» · Fase 0 · delimitación
* La dualidad fuerte para el problema escalar con $S$ compacto es el Lema 0.1 (Sion), adaptación directa del Teorema 1 de
  `BO_Big`. La versión matricial con $\Sigma(S)=I_d$ se reduce a ella (Proposición 0.5). Solo la versión con $S$ no compacto
  (B2) y la normalización por traza requieren trabajo nuevo, de naturaleza técnica. Clasificación: (a)/(b), no columna vertebral.

---

## Fase 1 — errores propios y afirmaciones corregidas

### E-010 — Cota inferior numérica falsa en $\Omega$ continuo · Fase 1 · corregido
* **Síntoma:** en el caso simétrico $S_{\rm bg}=[-2,-1]\cup[1,2]$, $\varepsilon=10^{-2}$, el solver declaraba brecha $\sim10^{-13}$, pero el certificado fallaba. La medida dual violaba $|G|\le2\varepsilon$ en un
  factor $1{,}0000018$ cerca de $\omega=1{,}683$.
* **Causa:** `_scan_nodes` barría solo el intervalo entre los nodos activos. Si se podaba un extremo de $\Omega$, el tramo exterior no se miraba.
* **Correcto:** se barre siempre $[\omega_1,\omega_2]$ completo. El valor pasa de 0,268995125 a 0,268994921 (ya certificado). Test: `test_ray_lower_bound_is_feasible_on_all_of_omega`.
* **Alcance:** los valores con certificado no dependen de ese barrido y no cambian.

### E-011 — Dato euclídeo oculto por la regla de suma · Fase 1 · precisión necesaria
* Con núcleo fermiónico $e^{-\tau r}/(1+e^{-\beta r})$ y $\mu(S)=1$ se tiene $G(\beta)=1-G(0)$. Medir $\tau\in[0,T]$ con $T<\beta$ incluye de hecho el punto $\tau=\beta$. Toda comparación de ventanas $[0,T]$ debe usar el
  núcleo de Laplace puro o declarar esta información extra. Una ejecución con $\beta=1000$ parecía refutar la ley euclídea por este motivo.

### K-003 — H-B1 en su forma cruda · Fase 1 · **refinada**
* **Original:** $\log(1/\Delta)=(g(r_0,\infty)+o(1))L/\log L$, $N_{\rm opt}\sim L/(2\log L)$.
* **Resultado:** el orden principal es compatible con los datos, pero inútil cuantitativamente: el cociente entre la ley refinada y la cruda vale aún 1,35 en $L=10^6$. **Reemplazo** `[CONJ]`: $U=g\,y+O(\beta)$ con
  $y=L/W_0(4L/(e\beta\,\mathrm{cap}\,S_{\rm bg}))$ (`docs/PHASE1_DISCOVERY.md` §2.2).

### K-004 — H-B2 · Fase 1 · **precisada**
* El orden $\sqrt{a\beta L}$ sobrevive, ahora con constante $\sqrt{8/\pi}$, número de nodos saturados $\sim(2/\pi^2)L$ y ruido crítico $\varepsilon_c=e^{-\pi a\beta/2}$, por encima del cual $\Delta\approx\varepsilon$ salvo constante. `[CONJ]`

### K-005 — H-B3 en espectro no acotado · Fase 1 · **refutada**
* **Original:** «para $S$ no acotado, el análogo de H-B2» (es decir, $\log(1/\Delta)\asymp\sqrt L$).
* **Resultado:** sin brecha y con $S=\mathbb R$ la estabilidad es solo **logarítmica**: $\Delta_\varepsilon\asymp L^{-\beta\eta/\pi}$. El exponente depende de $\beta$, en contra de la «independencia de $\beta$ a primer orden», que solo vale para
  $W$ fijo y $L\to\infty$. Prueba esbozada; cotas explícitas comprobadas frente a los valores certificados.

### K-006 — «Con $n=2$ un nodo óptimo queda en el interior» (Exp. 1D) · Fase 1 · **falso, artefacto**
* La primera búsqueda (Nelder–Mead con 3 arranques, $\varepsilon=10^{-2}$) dio un par con $\mathrm{Im}\,z=1{,}88$ y $-\log\Delta=2{,}629$. El mejor par en la frontera alcanza 2,922: era un mínimo local. No queda evidencia de óptimos interiores.

### K-007 — C2.2 «exponente $\gamma(\vartheta)$ dependiente del ángulo de Friedrichs» · Fase 1 · **trivializada**
* El exponente toma solo dos valores: $\gamma(S_1\cup S_2)$ si $\vartheta=0$ y $\min(\gamma(S_1),\gamma(S_2))$ si $\vartheta\ne0$. El ángulo entra en la constante a través de $\varepsilon/\sin\vartheta$. Argumento de una línea
  ($\|\alpha P_1+\beta P_2\|\ge|\alpha|\sin\vartheta$); se escribirá en la Fase 2. No sostiene un pilar.

### K-008 — Caso abierto de K-002 ($G_{12}$ solo en $\mathbb C_+$) · Fase 1 · **resuelto numéricamente**
* Sí hay ganancia, y es de exponente: $\omega(0;W)$ en vez de $\omega(0;W\cup\bar W)$. `[NUM]` + argumento de dos constantes; prueba en la Fase 2.

### K-009 — «Racionalidad de las medidas armónicas» y constante $C(g)$ (Exp. 1A) · Fase 1 · **sin efecto observado**
* La constante oscila de forma acotada en el caso racional (simétrico) y en el genérico, con amplitud parecida. No se enunciará ningún teorema al respecto.

---

## Fase 2

### E-012 — Cotas sin brecha de la Fase 1: correctas pero no óptimas · Fase 2 · mejoradas
* Las cotas de `docs/PHASE1_DISCOVERY.md` §2.3 (factor 2 en la superior; función exterior en la inferior) quedan **reemplazadas** por el Teorema 1B de `docs/THEORY.md`. La superior pierde el factor 2 usando
  $\operatorname{Re}\,[1/(B_Nb)]$ como residuo; la inferior usa medidas de Clark y el factor interior $e^{i\tau z}$.
* Sin esa mejora, el límite de $\eta_{\min}$ de T1 no estaba justificado: un factor constante en $D$ cambia $\log(1/\delta)$ por $\log(2/\delta)$. Con 1B sí se demuestra (Teorema 1D).

### E-013 — T1: de dos constantes a un límite · Fase 2 · mejorado
* El plan de la Fase 1 daba el caso sin brecha con constantes distintas arriba y abajo. La densidad de equilibrio con restricción es elemental, y el límite existe: $C_*(\pi/2)^p$ (Teorema 1F). La conjetura `[CONJ]` B3 de la Fase 1 predecía el mismo valor; ahora es `[DEM]` para $L\to\infty$.

### E-014 — Desigualdad submedia con polos en la frontera · Fase 2 · corregido antes de publicar
* La primera redacción del paso 2 de 2.7 no justificaba (2.2). Sustituida por una comparación de tipo Phragmén–Lindelöf.

### K-010 — Construcción con $\le g$ ceros parásitos (Widom / Gonchar–Rakhmanov–Stahl) · Fase 2 · innecesaria
* La especificación la proponía para $g\ge2$. La regla $R=\frac1h+\sum_ke^{-2c_k}h^{(k)}$ (Lema 2.4) es racional y no introduce ceros parásitos.

### Estado de las leyes `[CONJ]` de la Fase 1
* **B3** (sin brecha): `[DEM]` cuando $L\to\infty$ (1F). **B2** (semirrecta): `[DEM]` salvo constantes cuando $L\to\infty$ (3B). **B1** (acotado): `[DEM]` en término principal, con el segundo acotado (3A); la constante con $\operatorname{cap}$ sigue `[CONJ]`. La uniformidad en $\beta$ sigue `[CONJ]` en los tres casos.

---

## Fase 3

### E-015 — Alcance de «testigo de separación no conmutativa» · Fase 3 · precisado
* La especificación pide un testigo $2\times2$ de separación **no conmutativa**. El testigo existe y está en Lean ($0$ frente a $\frac1{15}$), pero lo que separa es que las proyecciones sean **distintas**. Dos proyecciones ortogonales conmutan y también dan $0$. El texto no debe atribuir la ganancia a la no conmutatividad.

### E-016 — Ley de ruido pequeño: faltaba en `docs/THEORY.md` · Fase 3 · añadida
* La Fase 3 la pide en Lean y `docs/THEORY.md` no la enunciaba. Añadida como Lema 0.7, con atribución al Teorema 4 de `BO_Big`. La existencia del certificado es una **hipótesis**; el ejemplo de cinco puntos ($\varepsilon^*=\frac14$) demuestra que no es vacía.

### D-002 — Qué no se ha formalizado · Fase 3 · delimitación
* Las cotas inferiores de los Teoremas 1–3, la constante exacta de 1F y todo el Teorema 2 siguen solo en papel. Mathlib v4.20.0 no trae la representación de Herglotz ni la medida armónica. Inventario en `docs/LEAN_STATUS.md` §4.

---

## Fase 4

### E-017 — El solver podía dar cotas superiores falsas cuando no había certificado · Fase 4 · corregido antes de congelar el protocolo
* **Qué se vio.** En un piloto, con la rejilla truncada a 32 frecuencias la ambigüedad salía *menor* ($0{,}0408212$) que con la rejilla completa ($0{,}0408254$), y el resultado dependía de los nodos iniciales en la quinta cifra, con brecha aparente $10^{-14}$. El valor correcto es $0{,}0408268518$.
* **Causas.** (1) El barrido del residuo aceptaba el extremo de una banda como máximo local sin mirar si la función subía hacia dentro, y en bandas anchas la malla no acumulaba puntos en los extremos. (2) Con $\Omega$ dado como lista finita y un
  subconjunto inicial de nodos, los demás no se miraban nunca. (3) Varias comparaciones se hacían en doble precisión, también el denominador de `certify_lower`, que por eso no era riguroso por debajo de $10^{-16}$ relativo.
* **Alcance.** Los certificados `[ARB]` son independientes del barrido y **rechazaban** los valores malos. El punto (3) no afecta a ninguno publicado: todos usaban holgura $\ge10^{-14}$. El punto (2) no se daba en ningún cálculo anterior.
* **Revisión.** Repetidos todos los cálculos de la Fase 1 que no llevaban certificado o se derivan de valores sin certificar: 96 registros, 95 iguales. Cambia uno: `1a/symmetric_e12`, de $1{,}472688\cdot10^{-6}$ a $1{,}472660\cdot10^{-6}$ ($2\cdot10^{-5}$ relativo). Ya estaba marcado como no certificado; ahora lo está. Ninguna conclusión depende de él.
* **Regresión.** `tests/test_phase4.py`. **Regla desde ahora:** todo valor de la Fase 4 que se cite va certificado.

### E-018 — El solver caía cuando los datos no informan nada · Fase 4 · corregido con enmienda
* Con ruido tan grande que $\Delta=1$, ningún nodo queda activo y el solver terminaba con un error. Apareció en la primera corrida final. No era un valor falso. Historia completa en `docs/PHASE4_RESULTS.md`, enmienda 1.

### E-019 — «Con $\lceil L/2V\rceil+1$ frecuencias se está a factor 2» · Fase 4 · refutada como afirmación general
* Se cumple hasta $10^{-12}$ en los dos casos del protocolo, pero en `half_filled` falla en $10^{-14}$ (2,022, certificado). La pérdida depende del margen $n-L/2V\in[1,2)$. Lo correcto es lo que dice el Teorema 2: pérdida **acotada**, con constante que depende de la geometría. La observación de la Fase 1 ($\lceil\frac12\operatorname{cap}L\rceil$ nodos para factor $\le2$ en 33 de 36 casos) también es solo empírica.

### K-011 — «La regla minimax reconstruye mejor» · Fase 4 · descartada
* Con ruido aleatorio y espectros suaves nunca fue la mejor de siete métodos. Lo que aporta es la mejor garantía posible en el peor caso, y la prueba de que nadie puede garantizar más.

### D-003 — De dónde sale la ganancia matricial · Fase 4 · delimitación
* El exponente mejora por **conocer** las proyecciones. Las dos diagonales bastan para el mismo exponente salvo en la rotación simétrica $\sin(2\varphi+\vartheta)=0$; los elementos no diagonales mejoran la constante.

---

## Fase 5

### E-020 — «No depende de si el error es absoluto o relativo» · Fase 5 · corregido
* La introducción lo decía sin condiciones. Solo vale para pesos entre dos potencias de $1+\omega_k$, que es lo que demuestra 1.8.2.

### E-021 — «Las $n$ primeras frecuencias son las mejores», sin condición · Fase 5 · corregido
* En el espectro acotado la cota superior de las $n$ primeras exige que el ruido sea despreciable ($2n\log n+C''n\le L$). Faltaba decirlo.

### E-022 — «Clase invariante por conjugación unitaria» · Fase 5 · corregido
* La Proposición 0.6 se demuestra para la clase de todas las medidas matriciales positivas de masa total $I$, no para cualquier clase invariante.

### E-023 — Un intervalo impreso con doble signo negativo · Fase 5 · corregido
* Las macros `RayLo`, `RayHi` guardaban valores ya negativos y el texto anteponía otro signo. La diferencia $\log\Delta+\sqrt{8a\beta L/\pi}$ está entre $2{,}93$ y $3{,}14$. El comprobador de números no podía verlo: el número venía de los datos, y lo que fallaba era la frase.

### D-004 — Ruido aleatorio · Fase 5 · delimitación
* Se intentó refutar que el límite exacto sobreviva al ruido gaussiano independiente, porque promediar datos podría ayudar. No ayuda, y se demuestra (1.8.4). La cota inferior con ruido **correlacionado** no está demostrada.
