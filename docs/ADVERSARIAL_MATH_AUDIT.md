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

