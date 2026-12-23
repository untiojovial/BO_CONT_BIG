# FASE 1 — Descubrimiento, falsación y puerta Go/No-Go

Todas las cifras salen de `results/phase1/` (tablas en [`results/phase1/SUMMARY.md`](../results/phase1/SUMMARY.md), generadas desde los
JSON por `experiments/phase1/summarise.py`). Etiquetas: `[ARB]` intervalo certificado en aritmética de bolas; `[NUM]` numérico, nunca
prueba; `[CONJ]` no demostrado; `[CONOCIDO]`. **En esta fase no se añade ningún `[DEM]`**: los enunciados con prueba esbozada siguen siendo
`[CONJ]` hasta que la demostración completa esté en `docs/THEORY.md` (Fase 2).

Notación: $L=\log(1/\varepsilon)$; $\Delta_\varepsilon$ es la ambigüedad del Lema 0.1 (el error minimax es $\Delta_\varepsilon/2$); $g$ es la función de Green.

## 1. Resumen

1. **Ley de la rejilla de Matsubara: un problema de equilibrio con restricción.** `[CONJ]` Cada frecuencia puede usarse a lo sumo una vez, así que la
   densidad de nodos útiles no supera la de la rejilla, $\beta/2\pi$. De ahí sale un exponente $U(L)$ **sin parámetros ajustados** (§2). En los tres
   regímenes $-\log\Delta_\varepsilon-U(L)$ queda acotado en el rango calculado, con las reservas de §2.4.
2. **Tres leyes distintas** según el espectro cerca de $\infty$: $L/\log L$ (acotado), $\sqrt{a\beta L}$ (semirrecta con brecha), y potencia de $L$,
   $\Delta\asymp L^{-\beta\eta/\pi}$ (densidad suavizada, sin brecha). Ninguna es de Hölder.
3. **El caso sin brecha tiene una prueba corta y explícita** (§2.3). Sus dos cotas encierran todos los valores certificados con los que se han comparado.
4. **Ω continuo, 1–3 bandas:** $\Delta_\varepsilon=C\varepsilon^\gamma$ con $\gamma$ = medida armónica y $C$ oscilante pero acotada. Bastan
   $\lceil\tfrac12\mathrm{cap}\cdot L\rceil$ nodos.
5. **Matrices:** el exponente no varía de forma continua con el ángulo entre proyecciones: salta en $\vartheta=0$. El resultado es limpio pero breve;
   no sostiene un pilar propio.

**Decisión: GO** para Pilar B + teoría del potencial del Pilar A + núcleo Lean. **NO-GO** para el Pilar C como pilar; queda una proposición corta.

## 2. Experimento 1B — rejilla de Matsubara

### 2.1 El principio `[CONJ]`
Sea $H_{\omega_*}$ la medida armónica de $\{|\mathrm{Im}\,z|\ge\omega_*\}\cap i\mathbb R$ y $g_{\omega_*}$ la función de Green en
$\hat{\mathbb C}\setminus(S_{\rm bg}\cup\{i\omega:|\omega|\ge\omega_*\})$. Entonces
$$\log\frac1{\Delta_\varepsilon}\approx U(L)=\min_{\omega_*\ge0}\Bigl[L\,H_{\omega_*}(r_0)+\frac\beta\pi\int_0^{\omega_*}g_{\omega_*}(r_0,i\omega)\,d\omega\Bigr].$$
Por debajo de $\omega_*$ la rejilla está saturada (se usan todas las frecuencias, $N_{\rm sat}=\beta\omega_*/2\pi$); por encima sobran.

### 2.2 Formas cerradas
Derivadas a mano; coinciden con la minimización numérica (`tests/test_solver.py`). Como leyes para $\Delta_\varepsilon$ son `[CONJ]`.

| Régimen | $S$ | $U(L)$ | $\omega_*$ |
|---|---|---|---|
| B2 | $\{0\}\cup[a,\infty)$, $L_c=\pi a\beta/2$ | $L$ si $L\le L_c$; $\frac2\pi\bigl[L\arcsin\sqrt{L_c/L}+\sqrt{L_c(L-L_c)}\bigr]$ si $L>L_c$; $\sim\sqrt{8/\pi}\sqrt{a\beta L}$ | $2a\sqrt{\ell(\ell-1)}$, $\ell=L/L_c$ |
| B3 | $\mathbb R$, $z_*=i\eta$, $L_c=\beta\eta/2$ | $\frac2\pi\bigl[L\arcsin(L_c/L)+L_c\operatorname{arccosh}(L/L_c)\bigr]=\frac{\beta\eta}\pi\log L+O(1)$ | $2L/\beta$ |
| B1 | $\{0\}\cup S_{\rm bg}$ acotado | $g(0,\infty)\,y+O(\beta)$, $y=L/W_0\!\bigl(4L/(e\beta\,\mathrm{cap}\,S_{\rm bg})\bigr)$; $\sim g(0,\infty)L/\log L$ | $N_{\rm sat}\sim y/\pi$ |

Consecuencia física en B2: hay un **ruido crítico** $\varepsilon_c=e^{-\pi a\beta/2}$. Con más ruido que ese, $\Delta\approx\varepsilon$ salvo constante (limita el ruido);
con menos, limita la rejilla.

### 2.3 Caso sin brecha: cotas explícitas (prueba esbozada, `[CONJ]` hasta la Fase 2)
$B_N(z)=\prod_{k<N}\frac{z-i\omega_k}{z+i\omega_k}$, $D=\pi\eta\Delta_\varepsilon$ (normalizada por el máximo del núcleo), $z_*=E_0+i\eta$.
* **Superior.** La regla $\varphi(r)=\dfrac{B_N(z_*)}{B_N(r)\,(z_*-r)}$ es racional con polos solo en $z_*$ (residuo del objetivo) y en los nodos, y
  $|B_N|=1$ en $\mathbb R$. Da $D\le2|B_N(z_*)|+2\varepsilon\eta\sum_{k<N}\frac{|B_N(z_*)|}{|B_N'(i\omega_k)||z_*-i\omega_k|}$. Vale para todo $S\subset\mathbb R$.
* **Inferior** ($S=\mathbb R$). La medida con transformada $e^{i\phi}2s\,B_N\,O/(z+is)^2$, con $O$ exterior, $|O|\le1$ y $|O(i\omega)|\lesssim\varepsilon$ para $\omega\ge\omega_N$.
* $|B_N(z_*)|$ es un cociente de funciones Gamma, $\asymp N^{-\beta\eta/\pi}$, y $1/|B_N'(i\omega_k)|$ crece a lo sumo exponencialmente en $N$. Con $N=\kappa L$, $\kappa$ pequeña, ambas
  dan $c\,L^{-\beta\eta/\pi}\le\Delta_\varepsilon\le C\,L^{-\beta\eta/\pi}$ para $z_*\notin\Omega_\beta$.

Comprobación `[NUM]` frente a los valores certificados con $W=100$: las dos cotas encierran los 33 casos calculados, y la superior queda a un factor entre 1,07 y 2,05.
El factor de la superior crece despacio con $L$ en ese rango. La inferior es floja (factor hasta 38) porque no se ha optimizado.

### 2.4 Evidencia y reservas
Se define $\text{diff}=-\log\Delta_\varepsilon-U(L)$.

| Caso | Rango de $\varepsilon$ | Comportamiento de diff |
|---|---|---|
| B1, $[1,5]$, $\beta=1$ | $10^{-2}$ a $10^{-60}$ (10/11 `[ARB]`) | −2,58, −2,93, −3,12, −3,13, −3,15, −3,19, −3,08, −3,31, −3,17, −3,14, −3,35 |
| B1, $[1,5]$, $\beta=20$ | $10^{-2}$ a $10^{-14}$ (7/7 `[ARB]`) | +0,83, +0,57, +0,34, −0,01, −0,45, −1,09, −1,97 |
| B1, $[1,5]$, $\beta=5$ | $10^{-2}$ a $10^{-25}$ (9/9 `[ARB]`) | −1,41, −2,64, −2,91, −3,01, −3,11, −3,20, −3,22, −3,31, −3,28 |
| B1, $[1,5]$, $\beta=50$ | $10^{-2}$ a $10^{-14}$ (7/7 `[ARB]`) | +1,94, +1,84, +1,75, +1,66, +1,54, +1,47, +1,39 |
| B1, $\pm[1,5]$, $\beta=5$ | $10^{-2}$ a $10^{-14}$ (7/7 `[ARB]`) | −2,44, −2,62, −2,67, −2,59, −2,63, −2,68, −2,62 |
| B2, $[1,\infty)$, $\beta=1$ | $10^{-2}$ a $10^{-12}$ (5/6 `[ARB]`) | −2,76, −3,00, −2,99, −2,94, −2,89, −2,85 |
| B2, $[1,\infty)$, $\beta=20$ | $10^{-2}$ a $10^{-10}$ (5/5 `[ARB]`) | +0,81, +0,55, +0,32, −0,04, −0,51 |
| B2, $[1,\infty)$, $\beta=5$ | $10^{-2}$ a $10^{-10}$ (5/5 `[ARB]`) | −1,44, −2,75, −3,06, −3,15, −3,18 |
| B2, $[1,\infty)$, $\beta=50$ | $10^{-2}$ a $10^{-6}$ (3/3 `[ARB]`) | +1,93, +1,83, +1,74 |
| B3, $W=100$, $\beta=20$, $\eta=0.25$, $E_0=0$ | $10^{-2}$ a $10^{-12}$ (6/6 `[ARB]`) | −0,69, −0,69, −0,66, −0,63, −0,60, −0,59 |
| B3, $W=100$, $\beta=5$, $\eta=0.5$, $E_0=0$ | $10^{-2}$ a $10^{-14}$ (7/7 `[ARB]`) | +0,04, +0,29, +0,37, +0,41, +0,44, +0,46, +0,48 |
| B3, $W=100$, $\beta=5$, $\eta=1$, $E_0=0$ | $10^{-2}$ a $10^{-14}$ (7/7 `[ARB]`) | −1,24, −0,97, −0,84, −0,76, −0,71, −0,67, −0,65 |
| B3, $W=100$, $\beta=5$, $\eta=1$, $E_0=1$ | $10^{-2}$ a $10^{-12}$ (6/6 `[ARB]`) | −0,70, −0,52, −0,41, −0,33, −0,28, −0,24 |
| B3, $W=100$, $\beta=5$, $\eta=2$, $E_0=0$ | $10^{-2}$ a $10^{-14}$ (7/7 `[ARB]`) | −1,49, −0,67, −0,22, −0,06, +0,02, +0,09, +0,14 |
| B3, $W=2$, $\beta=5$, $\eta=1$, $E_0=0$ | $10^{-2}$ a $10^{-14}$ (7/7 `[ARB]`) | −1,14, −1,11, −1,17, −1,19, −1,17, −1,11, −1,04 |
| B3, $W=5$, $\beta=20$, $\eta=0.5$, $E_0=0$ | $10^{-2}$ a $10^{-10}$ (5/5 `[ARB]`) | −0,27, −0,02, +0,13, +0,17, +0,18 |

* **B1** (una banda y dos simétricas): diff estabilizado. Es la evidencia más fuerte. Con $\beta=20$ y $50$ el rango calculado no llega al régimen asintótico
  (saturación hacia $\varepsilon\sim10^{-14}$ con $\beta=20$; nunca con $\beta=50$): esos casos solo muestran la fase limitada por ruido y la transición.
* **B2:** diff deriva despacio. Es compatible con $U+O(1)$ y también con $U+O(\log L)$; **los datos no distinguen**. La Fase 2 debe demostrar el término principal
  $\sqrt{8/\pi}\sqrt{a\beta L}$ y no prometer $O(1)$. El coste crece unas 8 veces por cada dos dígitos; las ejecuciones se detuvieron en los rangos de la tabla y el único valor a $10^{-12}$ ($\beta=1$) no está certificado.
* **B3:** la deriva se frena, como la corrección $O(\log L/L)$ esperable, y aquí sí hay cotas por ambos lados.
* El cociente $U/(g\,L/\log L)$ aún vale 1,35 en $L=10^6$: **la forma cruda $L/\log L$ de H-B1 no sirve para comparar con datos**; hay que usar la forma con $W_0$.

### 2.5 $N_{\rm opt}$ y $\eta_{\min}$ `[NUM]`
Primeras $N$ frecuencias necesarias para quedar a factor 2 de la rejilla completa, $S=\{0\}\cup[1,5]$:

| $\beta$ | $10^{-2}$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ | $10^{-10}$ | $10^{-12}$ | $10^{-14}$ |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 2 | 3 | 4 | 4 | 5 |
| 5 | 1 | 3 | 4 | 5 | 6 | 7 | 8 |
| 20 | 1 | 2 | 3 | 5 | 6 | 9 | 10 |

Resolución mínima con tolerancia $\delta=0{,}1$ ($D(\eta_{\min})=\delta$, $W=60$, $\beta=5$); «ley» es la solución de $U=\log(1/\delta)$, sin ajustar la constante:

| $\varepsilon$ | $\beta\eta_{\min}$ | ley | cociente |
|---|---|---|---|
| $10^{-2}$ | 2,429 | 2,378 | 1,02 |
| $10^{-4}$ | 1,987 | 1,800 | 1,10 |
| $10^{-6}$ | 1,783 | 1,591 | 1,12 |
| $10^{-8}$ | 1,661 | 1,472 | 1,13 |
| $10^{-10}$ | 1,574 | 1,394 | 1,13 |

### 2.6 Tiempo euclídeo `[NUM]`
Los datos completos en $\tau\in[0,\beta]$ siguen la misma ley que la rejilla de Matsubara (B2 con $T=\beta$). Es una comprobación en malla, con diferencias de hasta ~2,6 % entre malla gruesa y
fina: no está al nivel de las demás. **Aviso:** con núcleo fermiónico y $\mu(S)=1$, $G(\beta)=1-G(0)$, así que los datos en $[0,\beta/2]$ incluyen sin decirlo
$\tau=\beta$ (E-011).

## 3. Experimento 1A — Ω continuo y varias bandas

* **Exponente.** $\gamma=\omega(0;\Omega,\hat{\mathbb C}\setminus(S_{\rm bg}\cup\Omega))$ por la ecuación de Symm, con ≥30 dígitos estables al refinar en seis configuraciones `[NUM]`.
  En una banda coincide con el Teorema 13 de `BO_Big` con diferencia $7\cdot10^{-31}$. Esto respalda la identificación de E-006 cuando $\infty\in\Omega$.
* **Ley.** Con $\Omega=\pm i[1,4]$ y $\varepsilon$ de $10^{-2}$ a $10^{-12}$, $\log(\Delta_\varepsilon/\varepsilon^\gamma)$ queda en estas bandas:

| Caso | $\gamma$ | mín. log C | máx. log C | $n(\varepsilon)$ medido | $\tfrac12\mathrm{cap}\,L$ |
|---|---|---|---|---|---|
| `above` [[1, 2], [3, 4]] | 0,71823 | 0,886 | 1,042 | 2, 3, 4, 5, 6, 7 | 1,1; 2,2; 3,2; 4,3; 5,4; 6,5 |
| `asym` [[-3, -1.5], [1, 2]] | 0,58272 | 1,040 | 1,179 | 2, 4, 5, 7, 8, 10 | 1,5; 3,1; 4,6; 6,1; 7,6; 9,2 |
| `internal` [[-1.5, -1], [0.75, 2]] | 0,49441 | 1,225 | 1,438 | 2, 3, 5, 6, 8, 9 | 1,5; 2,9; 4,4; 5,8; 7,3; 8,8 |
| `one_band` [[1, 5]] | 0,71011 | 0,856 | 1,004 | 2, 3, 4, 5, 6, 8 | 1,2; 2,3; 3,5; 4,7; 5,9; 7,0 |
| `symmetric` [[-2, -1], [1, 2]] | 0,53045 | 1,107 | 1,291 | 2, 3, 5, 6, 8, 9 | 1,5; 3,0; 4,5; 6,0; 7,5; 9,0 |
| `three` [[-3, -2], [1, 1.5], [2.5, 3]] | 0,61980 | 1,074 | 1,174 | 2, 4, 5, 7, 8, 10 | 1,5; 3,0; 4,5; 6,0; 7,5; 9,1 |

* **Nodos.** $n(\varepsilon)$ es el mínimo número de nodos en los cuantiles de la medida de equilibrio para quedar a factor ≤2. Coincide con $\lceil\tfrac12\mathrm{cap}\cdot L\rceil$ en 33 de 36 casos y en
  el resto difiere en 1. Confirma E-003 también con varias bandas: la capacidad entra multiplicando.
* **Medidas armónicas racionales o irracionales.** La constante oscila sin tendencia en ambos casos (simétrico: racional; asimétrico: genérico), con amplitud parecida. No se ve
  ningún efecto aritmético en el orden de magnitud, luego **no se enunciará ningún teorema sobre racionalidad**.

## 4. Experimento 1C — matrices `[NUM]`, doble precisión

* **Control.** El colapso escalar se reproduce con error relativo entre $2\cdot10^{-10}$ y $1{,}3\cdot10^{-7}$. No es precisión de máquina: es la tolerancia del solver cónico dividida por un $\Delta$ cada vez menor.
* **$G_{12}$ solo en $\mathbb C_+$.** Hay ganancia real al medir la matriz completa, y cambia el **exponente**: la medida es compleja y el dato está en un solo semiplano, así que $\gamma$ pasa de
  $\omega(0;W\cup\bar W)$ a $\omega(0;W)$. En $S=\{0\}\cup[1,5]$: 0,710 frente a 0,489; pendientes medidas 0,69–0,75 y 0,45–0,48. Cierra el caso que dejó abierto K-002.
* **Proyecciones no conmutativas.** Bandas $S_1,S_2$ sobre proyecciones de rango uno a ángulo $\vartheta$. Como $\|\alpha P_1+\beta P_2\|_{\rm op}\ge|\alpha|\sin\vartheta$,
  $$\Delta^{S_1}(\varepsilon)\le\Delta_\vartheta(\varepsilon)\le\Delta^{S_1}(\varepsilon/\sin\vartheta)+\Delta^{S_2}(\varepsilon/\sin\vartheta).$$
  El exponente es $\min(\gamma(S_1),\gamma(S_2))$ para todo $\vartheta\ne0$ y $\gamma(S_1\cup S_2)$, menor, en $\vartheta=0$. Las desigualdades se cumplen en todos los casos calculados, pero
  **el salto no se ve en los datos**: 0,738 frente a 0,713 no se separan con $\varepsilon\ge10^{-5}$. El apoyo es el argumento, no el experimento.

## 5. Experimento 1D — ¿colapsan los nodos a la frontera? `[NUM]`

Con la región completa $\{\mathrm{Im}\,z\ge\eta_0\}$ la respuesta es exacta por el principio del máximo: equivale a la recta frontera. Con $n=1$ y $n=2$ nodos libres el óptimo encontrado está
en $\mathrm{Im}\,z=\eta_0$ y no es simétrico respecto de $r_0$. **Corrección de un resultado preliminar:** la primera búsqueda daba un óptimo con un nodo interior; era un mínimo local de Nelder–Mead (K-006).
Alcance: tres casos con $n=2$, sin garantía de óptimo global. No se enunciará como teorema.

## 6. Fiabilidad del software

* Primal y dual independientes; el valor se acepta con brecha relativa pequeña y después se certifica en aritmética de bolas por una vía separada del solver. De 163 valores, 146 están certificados y 144 de ellos con anchura relativa $<10^{-10}$; los demás son `[NUM]`.
* Contraste externo: Clarabel (doble precisión) y la fórmula cerrada de `BO_Big` con $n=1,2,3$ nodos (diferencia relativa $<10^{-13}$).
* **Error encontrado y corregido (E-010):** el barrido de $\Omega$ continuo no miraba más allá de los nodos activos y podía dar una cota inferior falsa. Lo delató la falta de certificado. Hay test de regresión.
* `tests/`: 29 pasan, ninguno omitido ni fallido.

**Lo que pedía la especificación y no se ha hecho o se ha hecho en parte:**
* 1B: B2 no llega a $10^{-14}$ (tabla de §2.4); las dos bandas simétricas solo con $\beta=5$; $\eta_{\min}$ solo con $\beta=5$ (con $S=\mathbb R$ el cambio de escala reduce $\beta$ a un cambio de $\varepsilon$).
* 1C: solo matrices $2\times2$. Para el control, el Lema 0.4 `[DEM]` cubre todo $d$; para el ángulo y $G_{12}$ no se ha calculado $3\times3$.
* 1C: la brecha afín/no lineal (Test 4) no se ha calculado; en el caso isótropo la descarta la Proposición 0.5 `[DEM]` y en el no conmutativo queda abierta.
* 1D: $n\ge3$ nodos libres no se ha explorado.
* No se han ejecutado los tests ni `lake build` de `BO_Big`; se usan sus fórmulas como `[CONOCIDO]`, y las que se usan aquí se han contrastado numéricamente.

## 7. Prioridad

Búsquedas nuevas en arXiv y web el 2026-12-23: no aparece la ley de equilibrio con restricción para datos de Matsubara ni un exponente en $\varepsilon$ para la rejilla completa. Eso significa «no encontrada en estas
búsquedas», no «nueva»: MathSciNet y zbMATH siguen sin consultar. Antecedentes que hay que citar: equilibrio con restricción (Rakhmanov; Dragnev–Saff), imposibilidad con muestras
equiespaciadas (Platte–Trefethen–Kuijlaars 2011), corte heurístico $E_c\sim\tau^{-1}\log(1/\varepsilon)$ (arXiv:2605.10545). Detalle en `docs/PRIORITY_AUDIT.md` §7.

## 8. Puerta Go/No-Go

**Columna vertebral del artículo (cuatro teoremas):**

| | Enunciado objetivo | Estado | Riesgo |
|---|---|---|---|
| **T1** | Sin brecha: $c\,L^{-\beta\eta/\pi}\le\Delta_\varepsilon\le C\,L^{-\beta\eta/\pi}$, cotas explícitas; de ahí $\eta_{\min}\sim\pi\log(1/\delta)/(\beta\log L)$ | prueba esbozada en ambos sentidos | bajo |
| **T2** | Semirrecta: $\log(1/\Delta_\varepsilon)=(\sqrt{8/\pi}+o(1))\sqrt{a\beta L}$; en el límite $a\beta\to\infty$ con $L/a\beta$ fijo, la función $U$ y su transición en $\varepsilon_c$ | forma cerrada; falta discretizar la medida óptima con error $o(\sqrt L)$ | medio |
| **T3** | Acotado: $\log(1/\Delta_\varepsilon)=(g(r_0,\infty)+o(1))L/\log L$, con el refinamiento en $W_0$ | esbozo por ambos lados con los $N$ primeros nodos | medio |
| **T4** | Ω continuo compacto, $g$ bandas: $c\,\varepsilon^\gamma\le\Delta_\varepsilon\le C\varepsilon^\gamma$ y $n(\varepsilon)=\tfrac12\mathrm{cap}\cdot L+O(1)$ | sigue el esquema de `BO_Big` más control de ≤ $g$ ceros parásitos | medio; anticipación posible (Brown–Grabovsky 2024) |

* **GO — Pilares B y A.** T1–T3 son el núcleo; T4 aporta el contraste (Hölder con datos continuos, sub-Hölder en la rejilla).
* **GO — Pilar D (Lean).** Objetivo: la cota superior de T1, que solo usa productos finitos y fracciones simples.
* **NO-GO — Pilar C como pilar.** Quedan la Proposición del ángulo y la de $G_{12}$, breves; el resto, a un segundo artículo, como prevé la especificación.
* **NO-GO —** teoremas sobre racionalidad de medidas armónicas (§3) y sobre colapso de $n$ nodos libres (§5).

**Qué haría cambiar esta decisión:** encontrar T1 o el principio de equilibrio en la literatura no consultada, o que la discretización de T2 pierda un término del orden de $\sqrt L$.
