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
| A10 | $S=\mathbb R$ no es físico: todo modelo de retículo tiene banda finita. | Cierto. En la Fase 5 se demuestra la cota inferior para $S=[-R,R]$ con $R\ge c_0\log\frac1\varepsilon$ (`docs/THEORY.md` 1.8.3), con constante no óptima. Con $R$ fijo la ley deja de valer, y se dice. | **cerrado en la Fase 5** |
| A11 | 1A es conocido (Schwarz–Pick, disco de Weyl). | Probable. Se declara así y no se reivindica como novedad. La novedad que se propone es 1B–1E. | resiste con precisión |
| A12 | $\varepsilon$ tiene dimensiones de $G$; ¿qué significa $\log(1/\varepsilon)$? | Con $\beta,\eta,E_0$ fijos, cambiar de unidades suma una constante a $L$ y no altera los límites. En 1B todo es adimensional ($\varepsilon\eta$, $\varepsilon R_N$). | resiste |

**Cotejo con el código.** `tests/test_theorem1.py` comprueba a $10^{-40}$ los Lemas 1.2, 1.3 y 1.4(a) en cinco configuraciones (con $\kappa=\tfrac12,1,0{,}2$ y $E_0$ de ambos signos). El par extremal se construye desde las raíces de $\Theta=\pm1$ sin
usar la fórmula que se quiere comprobar. `experiments/phase2/t1_check.py`: los 33 valores calculados en la Fase 1 con $W=100$ caen entre las dos cotas de 1B.

## B. Teorema 2 (§2, ventana continua, multibanda)

| # | Objeción | Respuesta | Veredicto |
|---|---|---|---|
| B1 | Para $g\ge2$ el producto de Blaschke extremal es multiforme (Pell–Abel). | $h$ (Lema 2.3) tiene módulo constante **por banda**, con constantes distintas $e^{c_k}$ y periodos enteros. $c$ queda acotado porque la matriz de periodos es invertible módulo constantes. | resiste |
| B2 | $1/h$ no es racional: la regla no es una combinación de lecturas. | Lema 2.4: $R=\frac1h+\sum_ke^{-2c_k}h^{(k)}$ no salta en las bandas porque $\frac1{h_\pm}=e^{-2c_k}h_\mp$. No aparecen ceros ni polos extra, así que no hace falta el control de $\le g$ ceros parásitos que pedía la especificación. | resiste |
| B3 | La discretización de $\nu$ suele costar un factor polinómico en $n$, y (a) exige $O(1)$. | Con cuantiles, los nodos son la imagen analítica de los nodos de Chebyshev; el error es $O(e^{-cn})$ (Lema 2.2). El factor $m$ de $T_m'$ compensa el número de sumandos. | resiste |
| B4 | En la semirrecta los residuos de las frecuencias altas crecen ($\lvert Z'\rvert\sim x^{-2}$), y la suma sería $\sim n\,e^{NV}$. | Cierto con todos los nodos. Por eso la regla **quita el par de mayor frecuencia**; el factor $x^2$ compensa y en $r_0$ solo cuesta una constante. | **corregido** (al preparar la prueba) |
| B5 | Regularidad de $\nu$ en los extremos de $\Omega$: si la densidad no fuese analítica, $Z$ no lo sería. | Reflexión en la coordenada $s$ y suma de los dos lados: densidad **par** en $s$. Vale porque $\Omega$ es un segmento; no se afirma para otros arcos. | resiste |
| B6 | (2.2): $u$ no está acotada por arriba en la frontera. | La primera redacción no era correcta. Ahora: comparación con $s_j$, armónica positiva que crece como $\varrho^{-1/4}$, frente a $\log\frac1\varrho$. | **corregido** |
| B7 | $\lvert\hat P\rvert\le1/\varepsilon$ es falso en $E$ cerca de los polos, y una cota puntual costaría un $\log L$. | Se usa la media: desigualdad de tipo débil (Boole) y densidades en $L^{3/2}$; el coste es $O(1)$. | resiste |
| B8 | (c) puede ser vacía si $\omega/\nu$ se anula en algún punto. | Ambas densidades son positivas hasta los extremos (Hopf en la coordenada $s$). Calculado: $\kappa_0$ entre $0{,}15$ y $0{,}26$ en los casos de la Fase 1. | resiste |
| B9 | Lema 0.1 usa $S$ compacto; ¿y $K$ no acotado? | $K$ es compacto en todo §2. El caso no acotado no se afirma. | resiste con precisión |
| B10 | La especificación pide $\Omega$ y $S_{\rm bg}$ compactos regulares generales. | No se demuestra; declarado en 2.9. | **abierto** |
| B11 | ¿Es nuevo? Las leyes $\varepsilon^{\gamma}$ con medida armónica son clásicas (dos constantes; Trefethen 2020/2023; Demanet–Townsend). | El exponente no se reivindica. Se propone como nuevo: orden exacto por los dos lados con masa en $r_0$ y varias bandas; regla racional explícita; recuento $\frac L{2V}+O(1)$ con necesidad para **todo** diseño. `Pendiente de cotejo en original`. | resiste con precisión |

**Cotejo con el código.** `tests/test_theorem2.py`: Lemas 2.3 y 2.4 con $g=1,2$ (saltos de $R$ $<10^{-28}$, fracciones simples $<10^{-40}$); Lema 2.2 con la función de Green explícita de una banda; 2.8 por cuadratura directa ($10^{-20}$) y por la ecuación integral ($10^{-12}$; en la Fase 1, $7\cdot10^{-31}$).
**No llegan a los 40 dígitos** que pide la especificación los saltos de $R$ (los limita el truncamiento de la serie de Laurent) ni el Lema 2.2 (enunciado asintótico).
`experiments/phase2/t2_check.py`: en cinco configuraciones (una, dos y tres bandas) y $\varepsilon=10^{-2},\dots,10^{-12}$, regla explícita$/\Delta$ entre $1{,}67$ y $3{,}72$, y $\Delta/$par dual entre $1{,}67$ y $5{,}31$.

## C. Teorema 1F (límite exacto) y Teorema 3 (§3)

| # | Objeción | Respuesta | Veredicto |
|---|---|---|---|
| C1 | La densidad de equilibrio «sale» de un ansatz. | No se usa cómo se encontró: los Lemas 1.5 y 3.1 la verifican con una función explícita de $H^2(\mathbb C_+)$. Cotejado a $10^{-40}$ por cuadratura. | resiste |
| C2 | Un límite exacto exige errores $o(1)$ en $\log D$, y el muestreo pierde $O(1)$ nodos. | Todos los nodos bajos están en $I$ y se tratan con $\Gamma$, sin error. Los perdidos tienen $\omega\ge\omega_*-h$ y pesan $O(1/\omega_*)$ cada uno. | resiste |
| C3 | El error $O(\log L)$ en el potencial cambia $\varepsilon$ por $\varepsilon L^{C}$. | Se compensa con $\Lambda=L\mp C\log L$; $\log D$ depende de $\Lambda$ como $p\log\Lambda$ (1F, C) o $\sqrt\Lambda$ (B), y el cambio es $o(1)$. Las $C$ de (1.7) no dependen de $\Lambda$: no hay circularidad. | resiste |
| C4 | En la cota inferior hay que controlar **infinitos** nodos, y $I$ es finito. | Factor $e^{i\tau z}$ con $\tau=L^{-1/2}$ (1F; coste $\tau\eta\to0$) o $e^{-\psi}$ (3B, 3C; coste constante) más allá de $L^{3/2}$, $L^2$, $L$. La cola cortada en $X=L^4$ es despreciable hasta ahí. | resiste |
| C5 | 1F usa ceros en $W_I$, pero para la cota inferior los nodos $k\notin I$ no son ceros. | Ahí el potencial vale $\Lambda-O(\log L)$ porque $\omega_k>\omega_*-h$. | resiste |
| C6 | 3B sustituye $a>0$ por $a=0$ en el núcleo. | Diferencia armónica $P$, con (3.3). Para $\omega_k$ pequeño $P\sim\sqrt\Lambda$ es grande, pero ahí $v\le(1-c)\Lambda$. | resiste |
| C7 | 3B y 3C: $K$ no es compacto; masa en $\infty$. | Solo se usan las mitades sin compacidad (Lema 1.1). $\sigma(S)=0$ se comprueba con $G=O(\lvert z\rvert^{-3/2})$. | resiste |
| C8 | 3A: ¿$O(1)/\log L$ es ínfimo o esconde un factor en el exponente principal? | Las dos condiciones difieren en $CN$ frente a $2N\log N$. El término principal $g_\infty L/\log L$ es exacto; el siguiente está solo acotado. | resiste con precisión |
| C9 | La cota superior de 1F «para todo $S$ cerrado» y la inferior solo para $\mathbb R$. | Así está enunciado. | resiste con precisión |
| C10 | Los datos con $\beta=20,50$ contradicen 3B ($-\log\Delta-\sqrt{8a\beta L/\pi}$ llega a $-26$). | No: $L\le23$ y $L_c=\pi a\beta/2=31$ y $79$; no es el régimen asintótico. Con $\beta=1$ la diferencia está entre $-2{,}93$ y $-3{,}14$. Declarado en 3.6. | resiste con precisión |

**Cotejo.** `experiments/phase2/t3_check.py`: potenciales de equilibrio; cota superior de 1F dividida por el límite, $1{,}194$, $1{,}031$, $1{,}010$ para $L=10^2,10^3,10^4$. `t3_bounds.py`: la regla $h+1/h$ y el par dual encierran todos los valores contrastados; regla$/\Delta$ entre $1{,}00$ y $1{,}83$. El par dual usa solo los primeros nodos, no el
diseño de la prueba, y su cociente llega a $88$: **no** ilustra la constante $c$ de la cota inferior.

## D. Proposiciones 4.1 y 4.2

| # | Objeción | Respuesta | Veredicto |
|---|---|---|---|
| D1 | 4.1 supone $P_i$ conocidas. | Sí, está en el enunciado. Con $P_i$ desconocidas el problema es otro y no se trata. | resiste con precisión |
| D2 | El «salto» puede ser invisible en la práctica. | Cierto; se dice en el alcance. | resiste con precisión |
| D3 | 4.2: ¿la reducción a medidas complejas pierde algo por la positividad de $\Sigma$? | No: $\Sigma_\pm=\nu I\pm(\cdot)$ alcanza cualquier $\kappa$ con $\lVert\kappa\rVert\le2$. | resiste |
| D4 | 4.2 con $\omega_2=\infty$. | No se afirma: el extremo del arco sería $\infty$ y habría que quitar más nodos. | resiste con precisión |

## E. Pendiente

1. Lectura humana independiente de §1–§4 (la auditoría es del mismo agente que escribió las pruebas).
2. Cotejo bibliográfico: Weyl/Nevanlinna–Pick (1A), equilibrio con restricción (Rakhmanov; Dragnev–Saff; Beckermann–Kuijlaars), leyes $\varepsilon^\gamma$ (Demanet–Townsend; Trefethen), sección de ruido de Cuniberti–De Micheli–Viano 2001.
3. B10: $\Omega$ general en T2. (A10 quedó cerrado en la Fase 5.)
4. La segunda ronda, sobre el manuscrito, está en `paper/REVIEWER_2_AUDIT.md`.

