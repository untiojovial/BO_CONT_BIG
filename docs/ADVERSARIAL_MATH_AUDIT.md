# AUDITORÍA MATEMÁTICA ADVERSARIAL (Fase 2)

Cada demostración de `docs/THEORY.md` se revisa como lo haría un árbitro hostil: se busca el paso que falla, no la confirmación. La hace el mismo agente que escribió las pruebas, así que
**no equivale a una revisión independiente**; el Teorema 1 debe leerlo una persona antes de enviar nada.
Veredictos: **resiste** · **resiste con precisión** (había que acotar el enunciado) · **corregido** (había un error) · **abierto**.

## A. Teorema 1 (§1, régimen sin brecha)

| # | Objeción | Respuesta | Veredicto |
|---|---|---|---|
| A1 | $S=\mathbb R$ no es compacto: el Lema 0.1 (Sion, débil-$*$) no aplica. | No se usa. El Lema 1.1 toma solo las dos mitades sin compacidad: regla afín explícita (arriba) y argumento del punto medio (abajo). No se afirma que el supremo se alcance. | resiste |
| A2 | Los puntos de alternancia de la regla pueden incluir $\infty$, y ahí se escaparía masa. | Con $B=B_W$ finito y $\lambda B_W(\infty)=\pm1$ ocurre de verdad. Por eso el Lema 1.3 exige $B(E_0+iy)\to0$, y 1A y 1B usan el factor $e^{i\tau z}$, $\tau>0$; en 1A se pasa al límite $\tau\downarrow0$ en el valor, no en las medidas. | resiste |
| A3 | ¿Está justificado $\hat\rho_\pm(\{1\})=0$? | Convergencia dominada con cota 2 y el camino $b^{-1}(s)=E_0+i\eta\frac{1+s}{1-s}$, que es la semirrecta vertical de la hipótesis. | resiste |
| A4 | $1-\Theta^2$ puede anularse cerca de $\mathbb R$: la cota de $G_\rho$ sería inútil en los nodos. | En los nodos $k\ge N$, $\lvert B\rvert\le e^{-\tau\omega_k}<1$, y la cota usa $1-\lvert B\rvert^2$. No se evalúa cerca de $\mathbb R$. | resiste |
| A5 | $\sum_j\lvert\gamma_j\rvert$ podría crecer más que exponencialmente y arruinar 1C. | Lema 1.4(b): coeficiente multinomial con pesos $a,a,a^2$, $2a+a^2=1$; base exacta $3+2\sqrt2$ por nodo. Comprobado `[NUM]`. | resiste |
| A6 | $z_*$ en un nodo, o muy cerca. | Excluido en 1A–1C ($C_*=0$ solo ahí). $K$ y $C_*$ **no** son uniformes al acercarse a un nodo; 1D trabaja en $\eta\le\omega_0/2$, donde $K\le3$. | resiste con precisión |
| A7 | 1D intercambia $\varepsilon\to0$ y $\eta\to0$. | Las estimaciones de $q_N$, $R_N$ y $\tau_N\eta$ son uniformes en $0<\eta\le\omega_0/2$; el error en el exponente es $O(p)$ y $p\to0$. | resiste |
| A8 | 1D supone que $D_\varepsilon$ es monótona en $\eta$. | No: la cota inferior se prueba para todo $\eta\le\eta_c$, y la superior solo en $\eta_c$. | resiste |
| A9 | En 1E, un diseño $W$ podría elegir frecuencias altas o repetir. | $W$ es un conjunto; el producto de $n$ factores se minimiza (salvo un número finito) con los menores, porque $t_k$ crece para $k\ge k_0$. | resiste |
| A10 | $S=\mathbb R$ no es físico: todo modelo de retículo tiene banda finita. | Cierto y declarado en §1.5. La cota superior vale para todo $S$. La inferior con $W$ finito y grande **no está demostrada**; la evidencia con $W=100$ es `[NUM]`. | **abierto** |
| A11 | 1A es conocido (Schwarz–Pick, disco de Weyl). | Probable. Se declara así y no se reivindica como novedad. La novedad que se propone es 1B–1E. | resiste con precisión |
| A12 | $\varepsilon$ tiene dimensiones de $G$; ¿qué significa $\log(1/\varepsilon)$? | Con $\beta,\eta,E_0$ fijos, cambiar de unidades suma una constante a $L$ y no altera los límites. En 1B todo es adimensional ($\varepsilon\eta$, $\varepsilon R_N$). | resiste |

**Cotejo con el código.** `tests/test_theorem1.py` comprueba a $10^{-40}$ los Lemas 1.2, 1.3 y 1.4(a) en cinco configuraciones (con $\kappa=\tfrac12,1,0{,}2$ y $E_0$ de ambos signos). El par extremal se construye desde las raíces de $\Theta=\pm1$ sin
usar la fórmula que se quiere comprobar. `experiments/phase2/t1_check.py`: los 33 valores calculados en la Fase 1 con $W=100$ caen entre las dos cotas de 1B.
