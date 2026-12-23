# THEORY — Demostraciones completas

Este documento contiene las demostraciones completas de todo enunciado etiquetado `[DEM]` en el
repositorio. Las etiquetas siguen la regla epistemológica 1 de la especificación:
`[DEM]` demostrado aquí paso a paso; `[CONOCIDO]` resultado clásico o de `BO_Big` (no se reivindica);
`[CONJ]` conjetura; `[LEAN]` verificado además en `lean/` sin `sorry`. Cuando solo está verificada una parte se dice cuál; la
correspondencia enunciado a enunciado está en `docs/LEAN_STATUS.md`.

---

## §0. Resultados preliminares establecidos en la Fase 0

Estos resultados son elementales. Se demuestran aquí porque fijan **qué no es nuevo** y porque
delimitan con honestidad el Pilar C (véase `docs/ERRATA_AND_KILLS.md`, K-001 y K-002). Ninguno se
presentará como contribución principal del manuscrito.

### 0.0 Notación y modelo

* $S\subset\mathbb R$ compacto; $r_0\in S$. $\mathcal P(S)$: medidas de probabilidad de Borel en $S$.
* $M^d_I(S)$: medidas de Borel $\Sigma$ en $S$ con valores en matrices hermíticas $d\times d$,
  $\Sigma(E)\succeq0$ para todo boreliano $E$, y $\Sigma(S)=I_d$.
* $W=\{z_1,\dots,z_n\}\subset\mathbb C\setminus S$ finito. Núcleo $k_z(r)=1/(z-r)$, continuo en $S$.
* Transformada de Cauchy–Stieltjes: $G_\mu(z)=\int_S k_z\,d\mu$, $G_\Sigma(z)=\int_S k_z\,d\Sigma$.
* Funcional objetivo: $F\in C(S)$ real (por ejemplo $F=\mathbf 1_{\{r_0\}}$ si $r_0$ es aislado en $S$,
  o $F(r)=\frac{\eta}{\pi((r-E_0)^2+\eta^2)}$). Escalar: $L(\mu)=\int F\,d\mu$. Matricial:
  $Z(\Sigma)=\int F\,d\Sigma$ (hermítica).
* Ruido escalar: $|y_j-G_\mu(z_j)|\le\varepsilon$ (módulo complejo). Ruido matricial: $\|Y_j-G_\Sigma(z_j)\|\le\varepsilon$
  en una norma de Schatten $\|\cdot\|_p$, $1\le p\le\infty$ ($p=\infty$: norma de operador).
* Ambigüedad escalar:
  $$\Delta^{\rm s}_\varepsilon(W)=\sup\Bigl\{L(\mu_1)-L(\mu_2):\ \mu_i\in\mathcal P(S),\ \max_j|G_{\mu_1}(z_j)-G_{\mu_2}(z_j)|\le2\varepsilon\Bigr\}.$$
* Error minimax escalar: $E^{\rm s}_\varepsilon(W)=\inf_T\sup\{|T(y)-L(\mu)|:\mu\in\mathcal P(S),\ |y_j-G_\mu(z_j)|\le\varepsilon\ \forall j\}$,
  con el ínfimo sobre todas las aplicaciones $T:\mathbb C^n\to\mathbb R$.

Hechos usados repetidamente (todos inmediatos):

* (H1) Si $\Sigma$ es una medida matricial semidefinida positiva y $x\in\mathbb C^d$, entonces $x^*\Sigma x$ es una
  medida escalar positiva y $x^*\bigl(\int\varphi\,d\Sigma\bigr)x=\int\varphi\,d(x^*\Sigma x)$ para $\varphi$ acotada de Borel.
* (H2) Si $\varphi$ es real y $|\varphi|\le c$ en $S$, entonces $-c\,\Sigma(S)\preceq\int\varphi\,d\Sigma\preceq c\,\Sigma(S)$;
  con $\Sigma(S)=I$ se obtiene $\|\int\varphi\,d\Sigma\|_{\rm op}\le c$. (Por (H1): $|x^*(\int\varphi d\Sigma)x|\le c\,x^*\Sigma(S)x$.)
* (H3) $G_\Sigma(z)^*=G_\Sigma(\bar z)$, porque $\Sigma(E)$ es hermítica y $r$ es real.
* (H4) Para $A$ cualquiera y $v$ unitario, $|v^*Av|\le\|A\|_{\rm op}\le\|A\|_p$; y $\|c\,vv^*\|_p=|c|$ para todo $p$.

### Lema 0.1 (dualidad escalar; las reglas afines son óptimas) `[DEM]` `[LEAN]` ($\varepsilon>0$, sin compacidad)

*Es la adaptación al núcleo de Cauchy y al ruido en módulo complejo del Teorema 1 de `BO_Big`
(núcleo de relajación y ruido por componentes). El argumento (Sion) es el mismo; no se reivindica
como nuevo.*

Para $\varepsilon\ge0$,
$$\Delta^{\rm s}_\varepsilon(W)=2\inf_{c\in\mathbb R,\ \gamma\in\mathbb C^n}\Bigl\{\Bigl\|F-c-\operatorname{Re}\sum_j\gamma_jk_{z_j}\Bigr\|_{C(S)}+\varepsilon\sum_j|\gamma_j|\Bigr\},$$
y $E^{\rm s}_\varepsilon(W)=\Delta^{\rm s}_\varepsilon(W)/2$. Además, para cada $(c,\gamma)$ la regla afín
$T(y)=c+\operatorname{Re}\sum_j\gamma_jy_j$ tiene error en el peor caso a lo sumo
$\|F-c-\operatorname{Re}\sum\gamma_jk_{z_j}\|_{C(S)}+\varepsilon\sum|\gamma_j|$; por tanto el ínfimo sobre reglas afines
del error en el peor caso es exactamente $E^{\rm s}_\varepsilon(W)$.

*Demostración.*

1. *Conjunto de diferencias.* Sea $\mathcal D=\{\sigma\in M(S):\sigma(S)=0,\ \|\sigma\|_{TV}\le2\}$. Si $\mu_1,\mu_2\in\mathcal P(S)$,
   $\mu_1-\mu_2\in\mathcal D$. Recíprocamente, si $\sigma\in\mathcal D$ con descomposición de Jordan $\sigma=\sigma^+-\sigma^-$,
   entonces $\sigma^+(S)=\sigma^-(S)=:t\le1$; para cualquier $x\in S$, $\mu_1=\sigma^++(1-t)\delta_x$ y
   $\mu_2=\sigma^-+(1-t)\delta_x$ son probabilidades con $\mu_1-\mu_2=\sigma$. Luego
   $\Delta^{\rm s}_\varepsilon=\sup\{\int F\,d\sigma:\sigma\in\mathcal D,\ |(A\sigma)_j|\le2\varepsilon\ \forall j\}$ con $(A\sigma)_j=\int k_{z_j}d\sigma$.
2. *Compacidad.* $\mathcal D$ es convexo y cerrado en la topología débil-$*$ de $C(S)^*$ y está contenido en la bola de radio 2:
   es débil-$*$ compacto (Banach–Alaoglu).
3. *Lagrangiano.* Para $\sigma\in\mathcal D$ y $\gamma\in\mathbb C^n\cong\mathbb R^{2n}$, sea
   $\mathcal L(\sigma,\gamma)=\int F\,d\sigma-\operatorname{Re}\sum_j\gamma_j(A\sigma)_j+2\varepsilon\sum_j|\gamma_j|$.
   Es afín y débil-$*$ continua en $\sigma$ (porque $F,k_{z_j}\in C(S)$) y convexa y continua en $\gamma$.
   Por el teorema minimax de Sion, $\sup_{\sigma}\inf_{\gamma}\mathcal L=\inf_\gamma\sup_\sigma\mathcal L$.
4. *Lado izquierdo.* Si $|(A\sigma)_j|\le2\varepsilon$ para todo $j$, entonces
   $-\operatorname{Re}\gamma_j(A\sigma)_j+2\varepsilon|\gamma_j|\ge0$, con igualdad en $\gamma=0$: $\inf_\gamma\mathcal L=\int F\,d\sigma$.
   Si $|w_j|>2\varepsilon$ con $w=A\sigma$, tomando $\gamma_j=t\,\overline{w_j}/|w_j|$ y $\gamma_k=0$ ($k\ne j$) se obtiene
   $\mathcal L=\int F\,d\sigma+t(2\varepsilon-|w_j|)\to-\infty$. Por tanto $\sup_\sigma\inf_\gamma\mathcal L=\Delta^{\rm s}_\varepsilon$.
5. *Lado derecho.* $\sup_{\sigma\in\mathcal D}\int\varphi\,d\sigma=\max_S\varphi-\min_S\varphi=2\min_c\|\varphi-c\|_{C(S)}$ para
   $\varphi\in C(S)$ real (cota superior por $|\int\varphi d\sigma|=|\int(\varphi-c)d\sigma|\le2\|\varphi-c\|$, igualdad con
   $\sigma=\delta_{x_{\max}}-\delta_{x_{\min}}$ y $c$ el punto medio). Con $\varphi=F-\operatorname{Re}\sum\gamma_jk_{z_j}$ se obtiene la fórmula.
6. *Reglas afines.* Si $|y_j-G_\mu(z_j)|\le\varepsilon$,
   $T(y)-L(\mu)=\int(c+\operatorname{Re}\sum\gamma_jk_{z_j}-F)\,d\mu+\operatorname{Re}\sum\gamma_j(y_j-G_\mu(z_j))$ (usando $\mu(S)=1$), y
   cada término se acota como se indica.
7. *Cota inferior para todo estimador.* Si $(\mu_1,\mu_2)$ es admisible en la definición de $\Delta^{\rm s}_\varepsilon$, el dato
   $y=\tfrac12(G_{\mu_1}+G_{\mu_2})(z_j)$ dista a lo sumo $\varepsilon$ de ambos, así que para todo $T$,
   $\max_i|T(y)-L(\mu_i)|\ge\tfrac12(L(\mu_1)-L(\mu_2))$. Tomando supremo, $E^{\rm s}_\varepsilon\ge\Delta^{\rm s}_\varepsilon/2$, y
   por 5–6, $E^{\rm s}_\varepsilon\le\Delta^{\rm s}_\varepsilon/2$. $\square$

*Observación.* Si $S$ no es compacto (por ejemplo $S=\{0\}\cup[a,\infty)$, régimen B2) el paso 2 falla tal cual. Se tratará en
Fase 2 compactificando $S\cup\{\infty\}$ (los núcleos $k_z$ se extienden con $k_z(\infty)=0$) y comprobando que la masa en
$\infty$ no altera el supremo. Hasta entonces el Lema 0.1 solo se usa con $S$ compacto.

### Lema 0.2 (monotonía) `[DEM]`

Si $S\subset S'$ (con el mismo $F$ restringido) y $W\subset W'$, entonces $\Delta^{\rm s}_\varepsilon(W';S)\le\Delta^{\rm s}_\varepsilon(W;S)\le\Delta^{\rm s}_\varepsilon(W;S')$,
y $\varepsilon\mapsto\Delta^{\rm s}_\varepsilon$ es no decreciente.

*Demostración.* $\mathcal P(S)\subset\mathcal P(S')$ agranda el conjunto sobre el que se toma el supremo; $W\subset W'$ añade
restricciones; aumentar $\varepsilon$ relaja las restricciones. $\square$

*Consecuencias usadas en la auditoría:* (i) datos en una rejilla de Matsubara $\Omega_\beta\subset$ rayo continuo $\Rightarrow$
$\Delta_\varepsilon(\Omega_\beta)\ge\Delta_\varepsilon(\text{rayo})$; (ii) espectro acotado $\subset$ no acotado $\Rightarrow$
$\Delta^{B1}_\varepsilon\le\Delta^{B2}_\varepsilon$ cuando $\{0\}\cup[a,b]\subset\{0\}\cup[a,\infty)$.

### Lema 0.3 (diccionario con `BO_Big` y comparación de modelos de ruido) `[DEM]`

Sea $S=\{0\}\cup[a,b]$, $0<a<b<\infty$, $F=\mathbf 1_{\{0\}}$, y $W=\{\omega_1,\dots,\omega_n\}\subset[\omega_{\min},\omega_{\max}]$, $\omega_{\min}>0$.

(a) La lectura de `BO_Big` es $R_\mu(\omega)=G'(\omega)+iG''(\omega)=\int_S\frac{i\omega}{i\omega+r}\,d\mu(r)=\overline{i\omega\,G_\mu(i\omega)}$.

(b) Sea $\Delta^{\rm BO}_\varepsilon(W)$ la ambigüedad de `BO_Big` (ruido $\le\varepsilon$ en cada una de $G'$, $G''$) y
$\Delta^{\rm HOR}_\varepsilon(W)$ la de este proyecto con nodos $\{i\omega_j\}$ y ruido $\le\varepsilon$ en $|G(i\omega_j)|$. Entonces
$$\Delta^{\rm BO}_{\varepsilon\,\omega_{\min}/\sqrt2}(W)\ \le\ \Delta^{\rm HOR}_\varepsilon(W)\ \le\ \Delta^{\rm BO}_{\varepsilon\,\omega_{\max}}(W).$$
En particular $\Delta^{\rm HOR}_0(W)=\Delta^{\rm BO}_0(W)=\operatorname{sech}^2\bigl(\sum_jh(\omega_j)\bigr)$ (Teorema 2 de `BO_Big`, `[CONOCIDO]`).

*Demostración.* (a) $\overline{i\omega\int\frac{d\mu}{i\omega-r}}=\int\frac{-i\omega}{-i\omega-r}d\mu=\int\frac{i\omega}{i\omega+r}d\mu$.
(b) Sea $\Delta G=G_{\mu_1}(i\omega)-G_{\mu_2}(i\omega)$ y $\Delta R=\overline{i\omega\,\Delta G}$. Entonces
$\operatorname{Re}\Delta R=-\omega\operatorname{Im}\Delta G$ y $\operatorname{Im}\Delta R=-\omega\operatorname{Re}\Delta G$.
Si $|\Delta G|\le2\varepsilon$, ambas componentes de $\Delta R$ están acotadas por $2\varepsilon\omega\le2\varepsilon\omega_{\max}$: el par es
admisible para `BO_Big` con nivel $\varepsilon\omega_{\max}$, lo que da la desigualdad derecha. Si ambas componentes de $\Delta R$
están acotadas por $2\varepsilon'$, entonces $|\Delta G|=|\Delta R|/\omega\le2\sqrt2\varepsilon'/\omega_{\min}$: el par es admisible aquí con
nivel $\sqrt2\varepsilon'/\omega_{\min}$; con $\varepsilon'=\varepsilon\omega_{\min}/\sqrt2$ se obtiene la izquierda. Con $\varepsilon=0$ ambos lados coinciden. $\square$

*Consecuencia.* Sobre bandas acotadas $[\omega_{\min},\omega_{\max}]$ los exponentes en $\varepsilon$ se transfieren sin cambio. Para el
rayo completo ($\omega_{\max}=\infty$) **solo se transfiere la cota inferior**: $\Delta^{\rm HOR}_\varepsilon(\Omega)\ge c\,(\varepsilon\omega_{\min}/\sqrt2)^{\gamma}$
por el Teorema 13 de `BO_Big`. La cota superior $C\varepsilon^\gamma$ en la normalización de Cauchy **no** se deduce de este lema
(véase E-006 en `docs/ERRATA_AND_KILLS.md`).

### Lema 0.4 (Colapso Escalar, paso C0) `[DEM]` `[LEAN]` ($p=\infty$)

Sea $v\in\mathbb C^d$ unitario y $L_v(\Sigma)=v^*Z(\Sigma)v$. Sea
$\Delta^{\rm m}_\varepsilon(W)=\sup\{L_v(\Sigma_1)-L_v(\Sigma_2):\Sigma_i\in M^d_I(S),\ \max_j\|G_{\Sigma_1}(z_j)-G_{\Sigma_2}(z_j)\|_p\le2\varepsilon\}$.
Entonces $\Delta^{\rm m}_\varepsilon(W)=\Delta^{\rm s}_\varepsilon(W)$ para todo $p\in[1,\infty]$, todo $d\ge1$ y todo $v$.

*Demostración.* ($\ge$) Sean $\mu_1,\mu_2$ admisibles en el problema escalar y $\nu\in\mathcal P(S)$ cualquiera. Las medidas
$\Sigma_i=\mu_i\,vv^*+\nu\,(I-vv^*)$ son semidefinidas positivas con $\Sigma_i(S)=I$; $G_{\Sigma_1}-G_{\Sigma_2}=(G_{\mu_1}-G_{\mu_2})\,vv^*$
tiene norma $|G_{\mu_1}-G_{\mu_2}|\le2\varepsilon$ en toda norma de Schatten (H4); y $L_v(\Sigma_i)=L(\mu_i)$.
($\le$) Dadas $\Sigma_1,\Sigma_2$ admisibles, $\mu_i=v^*\Sigma_iv$ son probabilidades (H1 y $v^*Iv=1$), $G_{\mu_i}=v^*G_{\Sigma_i}v$ y
$|G_{\mu_1}-G_{\mu_2}|\le\|G_{\Sigma_1}-G_{\Sigma_2}\|_p\le2\varepsilon$ (H4), con $L(\mu_i)=L_v(\Sigma_i)$. $\square$

### Proposición 0.5 (sin brecha afín/no lineal en norma de operador; mata C2.3 en el caso isótropo) `[DEM]`

Con las hipótesis de 0.0 ($\Sigma(S)=I_d$, soporte común $S$, ruido en $\|\cdot\|_p$), el error minimax para estimar la matriz
completa $Z(\Sigma)$ en norma de operador,
$$E^{\rm m}_\varepsilon=\inf_{\hat Z}\ \sup\bigl\{\|\hat Z(Y)-Z(\Sigma)\|_{\rm op}:\ \Sigma\in M^d_I(S),\ \|Y_j-G_\Sigma(z_j)\|_p\le\varepsilon\ \forall j\bigr\},$$
es exactamente $E^{\rm s}_\varepsilon=\Delta^{\rm s}_\varepsilon/2$, y es límite de reglas matriciales **afines** de la forma
$\hat Z(Y)=c\,I+\sum_j\tfrac12(\gamma_jY_j+\bar\gamma_jY_j^*)$ (la regla escalar óptima «tensorizada»). En particular el radio de Chebyshev
(estimadores no lineales) coincide con el ínfimo sobre reglas afines: no hay brecha.

*Demostración.* *Cota superior.* Dado $\eta>0$, por el Lema 0.1 existen $(c,\gamma)$ con
$\|\varphi\|_{C(S)}+\varepsilon\sum|\gamma_j|\le\Delta^{\rm s}_\varepsilon/2+\eta$, donde $\varphi=c+\operatorname{Re}\sum_j\gamma_jk_{z_j}-F$ es real.
Sea $N_j=Y_j-G_\Sigma(z_j)$. Por (H3), $G_\Sigma(z_j)^*=\int\overline{k_{z_j}}\,d\Sigma$, así que, usando $\Sigma(S)=I$,
$$\hat Z(Y)-Z(\Sigma)=\int\varphi\,d\Sigma+\sum_j\tfrac12(\gamma_jN_j+\bar\gamma_jN_j^*).$$
Por (H2), $\|\int\varphi\,d\Sigma\|_{\rm op}\le\|\varphi\|_{C(S)}$; y $\|\tfrac12(\gamma N+\bar\gamma N^*)\|_{\rm op}\le|\gamma|\,\|N\|_{\rm op}\le|\gamma|\,\|N\|_p\le|\gamma|\varepsilon$.
Luego $\|\hat Z-Z\|_{\rm op}\le\Delta^{\rm s}_\varepsilon/2+\eta$.
*Cota inferior.* Sea $\hat Z$ cualquiera y $(\mu_1,\mu_2)$ admisible escalar. Con $v$ unitario y $\Sigma_i=\mu_ivv^*+\nu(I-vv^*)$ como en 0.4,
el dato $Y_j=\tfrac12(G_{\Sigma_1}+G_{\Sigma_2})(z_j)$ dista a lo sumo $\varepsilon$ de ambos en $\|\cdot\|_p$ y
$\|Z(\Sigma_1)-Z(\Sigma_2)\|_{\rm op}=|L(\mu_1)-L(\mu_2)|$. Así $\max_i\|\hat Z(Y)-Z(\Sigma_i)\|_{\rm op}\ge\tfrac12(L(\mu_1)-L(\mu_2))$, y el
supremo da $E^{\rm m}_\varepsilon\ge\Delta^{\rm s}_\varepsilon/2$. $\square$

*Alcance.* La no 1-inyectividad de $(H_d,\|\cdot\|_{\rm op})$ no produce brecha aquí porque el problema es «isótropo»: el conjunto de
medidas es invariante por conjugación unitaria y la regla escalar se tensoriza. Una brecha solo puede aparecer si se rompe la
isotropía (soportes con proyecciones espectrales no conmutativas, C2.2; normalización por traza; normas de error distintas en
datos y objetivo). Esa es la única parte de la pregunta C2.3 que queda abierta.

### Proposición 0.6 (acoplamiento fuera de la diagonal; mata C2.1 en el caso isótropo) `[DEM]`

Sea $d\ge2$ y $L_{12}(\Sigma)=\operatorname{Re}\,e_1^*Z(\Sigma)e_2$ (por ejemplo $\operatorname{Re}\Sigma_{12}(\{r_0\})$). Considérense dos tipos de datos:
(i) la matriz completa $Y_j$ con ruido $\|Y_j-G_\Sigma(z_j)\|_{\rm op}\le\varepsilon$; (ii) solo las entradas $y^{12}_j$ con
$|y^{12}_j-G_{\Sigma,12}(z_j)|\le\varepsilon$, en un conjunto $W$ **simétrico por conjugación** ($\bar W=W$). En ambos casos el error
minimax para $L_{12}$ es exactamente $\Delta^{\rm s}_\varepsilon/2$, el mismo que para una entrada diagonal: medir la matriz completa
no aporta ninguna ganancia frente a medir $G_{12}$ en $W\cup\bar W$.

*Demostración.* *Cota inferior (vale para (i) y (ii)).* Sean $u=(e_1+e_2)/\sqrt2$, $w=(e_1-e_2)/\sqrt2$ y $(\mu_1,\mu_2)$ admisible escalar.
Defínanse $\Sigma_1=\mu_1uu^*+\mu_2ww^*$, $\Sigma_2=\mu_2uu^*+\mu_1ww^*$ (en $d>2$ se añade $\nu(I-uu^*-ww^*)$). Ambas están en $M^d_I(S)$.
Como $e_1^*uu^*e_2=\tfrac12$ y $e_1^*ww^*e_2=-\tfrac12$:
$L_{12}(\Sigma_1)-L_{12}(\Sigma_2)=L(\mu_1)-L(\mu_2)$; $G_{\Sigma_1}-G_{\Sigma_2}=(G_{\mu_1}-G_{\mu_2})(uu^*-ww^*)$, de norma de operador
$|G_{\mu_1}-G_{\mu_2}|\le2\varepsilon$; y su entrada $(1,2)$ es $G_{\mu_1}-G_{\mu_2}$. El argumento del punto medio da la cota $\Delta^{\rm s}_\varepsilon/2$.
*Cota superior.* Con $(c,\gamma)$ como en 0.5, sea $\hat L=\operatorname{Re}\,e_1^*\hat Z e_2=\operatorname{Re}\sum_j\tfrac12\bigl(\gamma_jy^{12}_j+\bar\gamma_j\,\overline{y^{21}_j}\bigr)$
(el término $c\,e_1^*e_2$ es nulo). En (i) $y^{21}_j$ es un dato; en (ii) se usa $y^{21}_j:=\overline{y^{12}(\bar z_j)}$, que es legítimo porque
$G_{\Sigma,21}(z)=\overline{G_{\Sigma,12}(\bar z)}$ por (H3) y $\bar z_j\in W$, con el mismo error $\le\varepsilon$. Entonces
$\hat L-L_{12}=\operatorname{Re}\,e_1^*(\int\varphi\,d\Sigma)e_2+\operatorname{Re}\sum_j\tfrac12(\gamma_jn^{12}_j+\bar\gamma_j\overline{n^{21}_j})$, con
$|e_1^*Ae_2|\le\|A\|_{\rm op}\le\|\varphi\|_{C(S)}$ (H2) y el término de ruido acotado por $\varepsilon\sum|\gamma_j|$. $\square$

*Lo que queda abierto en C2.1.* El caso (ii) con $W\subset\mathbb C_+$ **no** simétrico (solo $G_{12}$ en frecuencias de Matsubara
positivas): falta $G_{21}=\overline{G_{12}(\bar z)}$ y la cota superior anterior no aplica. La cota inferior $\Delta^{\rm s}_\varepsilon/2$ sigue valiendo.
Si existe ganancia estricta de la matriz completa, solo puede estar ahí.

### Lema 0.7 (ley exacta de ruido pequeño) `[DEM]` `[LEAN]`

*Es la adaptación al núcleo de Cauchy y al ruido en módulo del Teorema 4 de `BO_Big`. No se reivindica como nuevo.*

Sean $(c,\gamma)$ una regla con $|F-c-\operatorname{Re}\sum_i\gamma_ik_{z_i}|\le E$ en $S$, y puntos $x_k\in S$ con signos $s_k=\pm1$ en los que ese residuo vale $Es_k$. Supóngase que hay pesos reales $\sigma_k$, $d_k$ y complejos $u_i$, $|u_i|\le1$, con
$$s_k\sigma_k>0,\quad\sum_k\sigma_k=0,\quad\sum_ks_k\sigma_k=2,\quad\sum_k\sigma_kk_{z_i}(x_k)=0;\qquad\sum_kd_k=0,\quad\sum_ks_kd_k=0,\quad\sum_kd_kk_{z_i}(x_k)=2u_i,\quad\gamma_iu_i=|\gamma_i| .$$
Entonces $\Delta_\varepsilon\le2E+2\varepsilon\sum_i|\gamma_i|$ para todo $\varepsilon\ge0$, con igualdad para
$$0\le\varepsilon\le\varepsilon^*:=\min\{-\sigma_k/d_k:\ \sigma_kd_k<0\} .$$

*Demostración.* La cota es el Lema 1.1(ii). Para la igualdad sea $w=\sigma+\varepsilon d$. Si $s_kd_k\ge0$, $s_kw_k\ge0$; si $s_kd_k<0$, $s_kw_k=s_k\sigma_k-\varepsilon|d_k|\ge0$ porque $\varepsilon\le-\sigma_k/d_k=|\sigma_k|/|d_k|$. Luego $\sum|w_k|=\sum s_kw_k=2$, $\sum w_k=0$ y
$|\sum_kw_kk_{z_i}(x_k)|=2\varepsilon|u_i|\le2\varepsilon$: $w$ es diferencia de dos espectros admisibles (Lema 0.1, paso 1). Además
$$\sum_kw_kF(x_k)=\sum_kw_k\Bigl(Es_k+c+\operatorname{Re}\sum_i\gamma_ik_{z_i}(x_k)\Bigr)=2E+\operatorname{Re}\sum_i2\varepsilon\gamma_iu_i=2E+2\varepsilon\sum_i|\gamma_i| .\qquad\square$$

*Ejemplo* (`example_ambiguity` en Lean). $S=\{-2,-1,0,1,2\}$, $F=\mathbf 1_{\{0\}}$, un nodo $z=i$. Con $c=-\frac7{16}$, $\gamma=\frac54i$, $E=\frac3{16}$, $s=(1,-1,1,-1,1)$, $\sigma=(\frac5{16},-\frac12,\frac38,-\frac12,\frac5{16})$, $d=(-\frac54,0,\frac52,0,-\frac54)$ y $u=-i$ se cumplen
las condiciones, y $\varepsilon^*=\frac14$. Por tanto $\Delta_\varepsilon=\frac38+\frac52\varepsilon$ en $[0,\frac14]$; en $\varepsilon^*$ alcanza el máximo trivial $1$ y ahí se queda. La hipótesis no es vacía.

---

## §1. Teorema 1: densidad suavizada sin brecha (régimen B3)

### 1.0 Planteamiento

* $\omega_k=\frac{2\pi}\beta(k+\kappa)$, $k\ge0$, con $\kappa\in(0,1]$ fijo: $\kappa=\frac12$ es la rejilla fermiónica; $\kappa=1$, la bosónica sin la frecuencia cero.
  $\Omega_\beta=\{i\omega_k\}_{k\ge0}\subset\mathbb C_+$.
* $z_*=E_0+i\eta$, $\eta>0$, $z_*\notin\Omega_\beta$. Objetivo: $A_\eta(E_0)[\mu]=\int F\,d\mu$ con
  $$F(r)=\frac1\pi\frac{\eta}{(r-E_0)^2+\eta^2}=-\frac1\pi\operatorname{Im}\frac1{z_*-r},\qquad\text{es decir}\quad \int F\,d\mu=-\tfrac1\pi\operatorname{Im}G_\mu(z_*).$$
* $S\subset\mathbb R$ cerrado, **no necesariamente compacto**; $\mathcal P(S)$ son las probabilidades de Borel. Para $W\subset\mathbb C_+$, $\Delta_\varepsilon(W;S)$ y el error minimax
  $E_\varepsilon(W;S)$ se definen como en 0.0. Normalización: $D_\varepsilon(W;S)=\pi\eta\,\Delta_\varepsilon(W;S)\in[0,1]$ (pues $0<F\le\frac1{\pi\eta}$).
* $B_W(z)=\prod_{w\in W}\frac{z-w}{z-\bar w}$, $q_W=|B_W(z_*)|$; para $W=\{i\omega_0,\dots,i\omega_{N-1}\}$ se escribe $B_N$, $q_N$. Factor en el objetivo:
  $b(z)=\frac{z-z_*}{z-\bar z_*}$.
* $x=\frac{\beta}{2\pi}(\eta-iE_0)$ y $p=2\operatorname{Re}x=\frac{\beta\eta}\pi$.

### Lema 1.1 (las dos mitades de la dualidad que no usan compacidad) `[DEM]` `[LEAN]`

(i) $E_\varepsilon(W;S)\ge\frac12\Delta_\varepsilon(W;S)$. (ii) Si $T(y)=c+\operatorname{Re}\sum_j\gamma_jy_j$ usa un número finito de nodos $z_j\in W$, entonces
$$\tfrac12\Delta_\varepsilon(W;S)\le E_\varepsilon(W;S)\le\sup_{r\in S}\Bigl|F(r)-c-\operatorname{Re}\sum_j\frac{\gamma_j}{z_j-r}\Bigr|+\varepsilon\sum_j|\gamma_j|.$$
*Demostración.* Los pasos 7 y 6 de la prueba del Lema 0.1 solo usan que $F$ y $k_{z_j}$ son acotadas y continuas y que $\mu(S)=1$. $\square$

### Lema 1.2 (regla explícita) `[DEM]` `[LEAN]`

Sea $W=\{z_1,\dots,z_N\}\subset\mathbb C_+$ de puntos distintos, $z_*\in\mathbb C_+\setminus W$, $q=q_W>0$. Existen $c\in\mathbb R$ y $\gamma\in\mathbb C^N$ con
$$\sup_{r\in\mathbb R}\Bigl|F(r)-c-\operatorname{Re}\sum_j\frac{\gamma_j}{z_j-r}\Bigr|\le\frac{q}{2\pi\eta},\qquad |\gamma_j|=\frac q{2\pi\eta}\,\frac{|z_j-\bar z_*|}{|z_j-z_*|\,|B_W'(z_j)|}.$$

*Demostración.* Sean $\alpha=\frac q{2\pi\eta}$, $\lambda=B_W(z_*)/q$ (unimodular) y $Q=\alpha\lambda/(B_Wb)$. Es racional, de igual grado en numerador y denominador, y sus polos son
$z_*,z_1,\dots,z_N$, simples por ser distintos. Luego $Q(r)=Q(\infty)+\frac{\varrho_*}{r-z_*}+\sum_j\frac{\varrho_j}{r-z_j}$ con
$$\varrho_*=\frac{\alpha\lambda}{B_W(z_*)\,b'(z_*)}=\frac{\alpha\cdot2i\eta}{q}=\frac i\pi,\qquad |\varrho_j|=\frac{\alpha}{|B_W'(z_j)||b(z_j)|},$$
porque $b'(z_*)=1/(z_*-\bar z_*)=1/(2i\eta)$. Para $r$ real, $r-\bar z_*=(r-E_0)+i\eta$ y
$\operatorname{Re}\frac{i/\pi}{r-z_*}=\operatorname{Re}\frac{i(r-\bar z_*)}{\pi|r-z_*|^2}=-\frac{\eta}{\pi|r-z_*|^2}=-F(r)$. Con $c=\operatorname{Re}Q(\infty)$ y $\gamma_j=-\varrho_j$,
$$F(r)-c-\operatorname{Re}\sum_j\frac{\gamma_j}{z_j-r}=-\operatorname{Re}Q(r),$$
y $|Q(r)|=\alpha$ en $\mathbb R$, porque $|B_W|=|b|=1$ allí. $\square$

### Lema 1.3 (par extremal) `[DEM]` `[LEAN]` (versión 1.8.1, para $|B|<1$ analítica en un entorno del disco cerrado)

Sea $B$ una función interior en $\mathbb C_+$ con $q=|B(z_*)|>0$ y $B(E_0+iy)\to0$ cuando $y\to\infty$. Existen $\rho_+,\rho_-\in\mathcal P(\mathbb R)$ con
$$\int F\,d\rho_+-\int F\,d\rho_-=\frac{q}{\pi\eta},\qquad |G_{\rho_+}(z)-G_{\rho_-}(z)|\le\frac{4\eta\,|B(z)|}{(1-|B(z)|^2)\,|z-\bar z_*|^2}\quad(z\in\mathbb C_+,\ |B(z)|<1).$$
Además $G_{\rho_+}-G_{\rho_-}$ se anula en los ceros de $B$.

*Demostración.*
1. *Funciones de parte real positiva.* Sea $\Theta=\lambda Bb$, $|\lambda|=1$ por elegir. En $\mathbb C_+$, $|\Theta|\le|b|<1$. Las funciones $H_\pm=\frac{1\pm\Theta}{1\mp\Theta}$ son analíticas, con
   parte real positiva, y valen $1$ en $z_*$. $b$ lleva $\mathbb C_+$ sobre $\mathbb D$ con $b(z_*)=0$, así que el teorema de representación de Herglotz da probabilidades $\hat\rho_\pm$ en $\mathbb T$ con
   $H_\pm(b^{-1}(w))=\int_{\mathbb T}\frac{\zeta+w}{\zeta-w}\,d\hat\rho_\pm(\zeta)$.
2. *No hay masa en $\infty$.* $b$ extiende $\mathbb R\cup\{\infty\}$ sobre $\mathbb T$ con $b(\infty)=1$. Por convergencia dominada ($\bigl|(1-s)\frac{\zeta+s}{\zeta-s}\bigr|\le2$),
   $\hat\rho_\pm(\{1\})=\lim_{s\uparrow1}\frac{1-s}2H_\pm(b^{-1}(s))$. Como $b^{-1}(s)=E_0+i\eta\frac{1+s}{1-s}$, la hipótesis da $\Theta\to0$ y $H_\pm\to1$ en ese camino, y el límite es $0$.
   Por tanto $\hat\rho_\pm$ es la imagen por $b$ de una probabilidad $\rho_\pm$ en $\mathbb R$.
3. *Cambio de núcleo.* $b(t)-b(z)=\frac{2i\eta(t-z)}{(t-\bar z_*)(z-\bar z_*)}$, de donde
   $\frac{b(t)+b(z)}{b(t)-b(z)}=\frac{(t-z_*)(z-\bar z_*)}{i\eta(t-z)}-1$. Sea $\rho=\rho_+-\rho_-$, de masa total $0$. Restando las dos representaciones y usando $\frac{t-z_*}{t-z}=1+\frac{z-z_*}{t-z}$,
   $$\frac{4\Theta}{1-\Theta^2}=H_+-H_-=\frac{z-\bar z_*}{i\eta}\int\frac{t-z_*}{t-z}\,d\rho(t)=-\frac{(z-\bar z_*)(z-z_*)}{i\eta}\,G_\rho(z).$$
   Como $\Theta=\lambda B\,\frac{z-z_*}{z-\bar z_*}$, resulta (en $z_*$ por continuidad)
   $$G_\rho(z)=-\frac{4i\eta\,\lambda B(z)}{(1-\Theta(z)^2)(z-\bar z_*)^2}.$$
4. *Conclusiones.* $|1-\Theta^2|\ge1-|B|^2$ da la cota. En $z_*$, $\Theta=0$ y $(z_*-\bar z_*)^2=-4\eta^2$, luego $G_\rho(z_*)=\frac i\eta\lambda B(z_*)$ y
   $\int F\,d\rho=-\frac1\pi\operatorname{Im}G_\rho(z_*)=-\frac1{\pi\eta}\operatorname{Re}(\lambda B(z_*))$. Se elige $\lambda$ con $\lambda B(z_*)=-q$. $\square$

*Observación.* $\rho_\pm$ son las medidas de Clark de $\Theta$ en $\pm1$, trasladadas a la recta. `BO_Big` usa medidas de Clark de polinomios en su propio problema; aquí el argumento es autónomo.

### Teorema 1A (valor exacto sin ruido) `[DEM]` `[LEAN]`

Para todo $W\subset\mathbb C_+$ finito,
$$\Delta_0(W;\mathbb R)=2E_0(W;\mathbb R)=\frac1{\pi\eta}\prod_{w\in W}\left|\frac{z_*-w}{z_*-\bar w}\right| .$$

*Demostración.* Si $z_*\in W$ ambos lados son $0$. Si no, ($\le$): Lemas 1.1(ii) y 1.2 con $\varepsilon=0$. ($\ge$): Lema 1.3 con $B=B_We^{i\tau z}$, $\tau>0$, que es interior y cumple $|B(E_0+iy)|\le e^{-\tau y}\to0$.
$G_{\rho_+}=G_{\rho_-}$ en $W$, así que $\Delta_0\ge\frac{q_We^{-\tau\eta}}{\pi\eta}$ para todo $\tau>0$; se hace $\tau\downarrow0$. Con 1.1(i) se obtiene también $E_0$. $\square$

*Alcance y prioridad.* Es la versión «peor caso» del radio del disco de Weyl en la interpolación de Nevanlinna–Pick, y es posible que sea folclore: `pendiente de cotejo en original`. No se reivindica como
novedad principal.

### Teorema 1B (cotas explícitas con ruido) `[DEM]` `[LEAN]`

Sea $\varepsilon>0$.
(a) Para todo $S\subset\mathbb R$ cerrado y todo $N\ge0$,
$$D_\varepsilon(\Omega_\beta;S)\le 2\pi\eta\,E_\varepsilon(\Omega_\beta;S)\le q_N\,(1+\varepsilon R_N),\qquad R_N=\sum_{k<N}\frac{|i\omega_k-\bar z_*|}{|i\omega_k-z_*|\,|B_N'(i\omega_k)|},$$
y la cota la alcanza una regla afín explícita que solo usa las $N$ primeras frecuencias.
(b) Para $S=\mathbb R$ y todo $N\ge0$,
$$D_\varepsilon(\Omega_\beta;\mathbb R)\ge q_N\,e^{-\tau_N\eta},\qquad \tau_N=\frac1{\omega_N}\operatorname{arsinh}\frac{\eta}{\varepsilon\,\bigl(E_0^2+(\omega_N+\eta)^2\bigr)} .$$

*Demostración.* (a) Lema 1.2 con $W=\{i\omega_k\}_{k<N}$, Lema 1.1(ii) y monotonía en $S$ (el supremo sobre $S$ no supera al de $\mathbb R$); para $N=0$ es la cota trivial $D\le1$ (regla constante).
(b) Lema 1.3 con $B=B_Ne^{i\tau z}$, $\tau=\tau_N>0$. Para $k<N$ la diferencia de transformadas es $0$. Para $k\ge N$, $|B(i\omega_k)|\le e^{-\tau\omega_k}$, $|i\omega_k-\bar z_*|^2=E_0^2+(\omega_k+\eta)^2$ y,
como $s\mapsto\frac s{1-s^2}$ crece en $(0,1)$,
$$|G_{\rho_+}-G_{\rho_-}|(i\omega_k)\le\frac{4\eta}{E_0^2+(\omega_k+\eta)^2}\,\frac{e^{-\tau\omega_k}}{1-e^{-2\tau\omega_k}}=\frac{2\eta}{\sinh(\tau\omega_k)\,(E_0^2+(\omega_k+\eta)^2)}.$$
Decrece en $\omega_k$, y en $\omega_N$ vale $2\varepsilon$ por definición de $\tau_N$. El par es admisible y $|B(z_*)|=q_Ne^{-\tau\eta}$. $\square$

### Lema 1.4 (asintótica de $q_N$ y crecimiento de $R_N$) `[DEM]` `[LEAN]`

(a) $q_N=\left|\frac{\Gamma(\kappa+x)}{\Gamma(\kappa-x)}\cdot\frac{\Gamma(N+\kappa-x)}{\Gamma(N+\kappa+x)}\right|$, luego $N^pq_N\to C_*:=\left|\frac{\Gamma(\kappa+x)}{\Gamma(\kappa-x)}\right|\in(0,\infty)$.
(b) $R_N\le K\,\frac{2\pi}\beta\,N^2(N+1)\,(1+\sqrt2)^{2N-1}$ con $K=\sup_k\frac{|i\omega_k-\bar z_*|}{|i\omega_k-z_*|}<\infty$.

*Demostración.* (a) $\left|\frac{z_*-i\omega_k}{z_*+i\omega_k}\right|=\left|\frac{-iz_*-\omega_k}{-iz_*+\omega_k}\right|=\left|\frac{k+\kappa-x}{k+\kappa+x}\right|$, pues $-iz_*=\eta-iE_0=\frac{2\pi}\beta x$. Se multiplica y se usa
$\Gamma(N+a)/\Gamma(N+b)\sim N^{a-b}$. $\kappa-x$ es polo de $\Gamma$ solo si $x=\kappa+m$ con $m\ge0$ entero, es decir, $z_*=i\omega_m$, excluido; $\operatorname{Re}(\kappa+x)>0$.
(b) $\frac1{|B_N'(i\omega_k)|}=2\omega_kP_k$, $P_k=\prod_{j<N,\,j\ne k}\frac{k+j+2\kappa}{|k-j|}$. Como $2\kappa\le2$,
$$P_k\le\frac{(N+k+1)!}{(k+1)!\,(2k+2)\,k!\,(N-1-k)!}=\frac{N+k+1}{2k+2}\binom{N+k}{k+1,\ k,\ N-1-k}.$$
Con $a=\sqrt2-1$ se tiene $a+a+a^2=1$, y el teorema multinomial da $\binom{N+k}{k+1,k,N-1-k}a^{k+1}a^{k}a^{2(N-1-k)}\le1$, esto es, el coeficiente es $\le a^{-(2N-1)}=(1+\sqrt2)^{2N-1}$ para todo $k$.
Además $\frac{N+k+1}{2k+2}\le\frac{N+1}2$ y $\omega_k\le\frac{2\pi}\beta N$. Se suman $N$ términos. $K<\infty$ porque el cociente tiende a $1$ y ningún denominador se anula. $\square$

### Teorema 1C (ley de estabilidad logarítmica) `[DEM]` `[LEAN]` (las dos mitades, con estas mismas constantes)

Sean $\beta,\eta,E_0$ fijos con $z_*\notin\Omega_\beta$, $L=\log(1/\varepsilon)$, $p=\beta\eta/\pi$. Entonces
$$C_*\Bigl(\frac2e\Bigr)^{p}\ \le\ \liminf_{\varepsilon\to0}L^{p}D_\varepsilon(\Omega_\beta;\mathbb R)\ \le\ \limsup_{\varepsilon\to0}L^{p}D_\varepsilon(\Omega_\beta;\mathbb R)\ \le\ C_*\bigl(\log(3+2\sqrt2)\bigr)^{p}.$$
En particular $\Delta_\varepsilon(\Omega_\beta;\mathbb R)\asymp(\log\frac1\varepsilon)^{-\beta\eta/\pi}$.

*Demostración.* *Superior.* Sea $\delta\in(0,1)$ y $N=\lfloor(1-\delta)L/\log(3+2\sqrt2)\rfloor$. Como $(1+\sqrt2)^2=3+2\sqrt2$, el Lema 1.4(b) da $\varepsilon R_N\le C N^3\varepsilon^{\delta}\to0$. Por 1B(a) y 1.4(a),
$\limsup L^pD_\varepsilon\le C_*\bigl(\log(3+2\sqrt2)/(1-\delta)\bigr)^p$; $\delta\downarrow0$.
*Inferior.* Sea $N=\lceil L/2\rceil$. El argumento de $\operatorname{arsinh}$ es $\le\frac\eta{\varepsilon\omega_N^2}$ y $\operatorname{arsinh}s\le\log(1+2s)$, así que $\operatorname{arsinh}(\cdot)\le L+O(1)$. Como
$\omega_N\sim\frac{2\pi}\beta\frac L2$, $\tau_N\eta\le\frac{\beta\eta}{\pi L}(L+O(1))(1+o(1))\to p$. Por 1B(b), $\liminf L^pD_\varepsilon\ge C_*2^pe^{-p}$. $\square$

### Teorema 1D (resolución espectral mínima) `[DEM]`

Fijos $\beta$, $E_0$ y una tolerancia $\delta\in(0,1)$, sea $\eta_{\min}(\varepsilon)=\inf\{\eta>0:\ D_\varepsilon(\Omega_\beta;\mathbb R)\le\delta\}$. Entonces
$$\lim_{\varepsilon\to0}\ \eta_{\min}(\varepsilon)\,\frac{\beta\,\log\log(1/\varepsilon)}{\pi\,\log(1/\delta)}=1 .$$

*Demostración.* Todo se hace uniformemente en $0<\eta\le\eta_0:=\omega_0/2=\pi\kappa/\beta$; ahí $z_*\notin\Omega_\beta$. Las constantes $O(1)$ dependen solo de $\beta,\kappa,E_0,\delta$.
1. *$q_N$ uniforme.* Con $\xi=\operatorname{Re}x=p/2\in(0,\kappa/2]$ e $y=\operatorname{Im}x$,
   $-\log q_N=\sum_{k<N}\int_{-\xi}^{\xi}\frac{s_k+u}{(s_k+u)^2+y^2}\,du$, $s_k=k+\kappa$. Como $|u|\le s_k/2$, el integrando es $\frac1{s_k}+O(s_k^{-2})$ uniformemente, y $-\log q_N=p\,(\log N+O(1))$ para $N\ge1$.
2. *Superior.* Con $N=\lfloor L/2\rfloor$: $K\le3$ (pues $\eta\le\omega_k/2$) y $\varepsilon R_N=O(L^3\varepsilon^{1-\log(1+\sqrt2)})\to0$, ya que $\log(1+\sqrt2)<1$. Luego $D_\varepsilon\le(1+o(1))e^{-p(\log L+O(1))}$. Para $c>1$ y
   $\eta=\eta_c:=\frac{c\,\pi\log(1/\delta)}{\beta\log L}$ se tiene $p\log L=c\log(1/\delta)$ y $p\to0$, de modo que $D_\varepsilon\le(1+o(1))\delta^c<\delta$ y $\eta_{\min}\le\eta_c$ para $\varepsilon$ pequeño.
3. *Inferior.* Con $N=\lceil L\rceil$: $\operatorname{arsinh}(\cdot)\le L+O(1)$ y $\eta/\omega_N\le\frac p{2N}$, luego $\tau_N\eta=O(p)$ y $D_\varepsilon\ge e^{-p\log L-O(p)}$. Para $c<1$ y **todo** $\eta\in(0,\eta_c]$,
   $p\log L\le c\log(1/\delta)$ y $p\le p(\eta_c)\to0$, así que $D_\varepsilon\ge\delta^c(1-o(1))>\delta$ uniformemente. Por tanto $\eta_{\min}\ge\eta_c$.
Se hace $c\to1$. (No se ha usado monotonía de $D_\varepsilon$ en $\eta$.) $\square$

### Teorema 1E (número de frecuencias útiles) `[DEM]` `[LEAN]` (solo el paso clave de la cota inferior: $D_0(W)\ge c\,|W|^{-p}$)

En las condiciones de 1C, sea $N_M(\varepsilon)$ el menor cardinal de $W\subset\Omega_\beta$ con $\Delta_\varepsilon(W;\mathbb R)\le M\,\Delta_\varepsilon(\Omega_\beta;\mathbb R)$. Para todo $M>\bigl(\frac e2\log(3+2\sqrt2)\bigr)^p$ existe $c=c(M)>0$ con
$$c\,L\ \le\ N_M(\varepsilon)\ \le\ \frac{L}{\log(3+2\sqrt2)}\qquad(\varepsilon\ \text{pequeño}),$$
y la cota inferior vale para todo $M\ge1$. La superior la realizan las primeras frecuencias.

*Demostración.* *Superior.* La regla de 1B(a) solo usa $N$ frecuencias; con la $N$ de la prueba de 1C, $L^pD_\varepsilon(W)\le C_*(\log(3+2\sqrt2)/(1-\delta))^p+o(1)$, menor que $M\,C_*(2/e)^p(1-o(1))$ para $\delta$ pequeño.
*Inferior.* Sea $|W|=n$. Por monotonía en $\varepsilon$ y 1A, $D_\varepsilon(W;\mathbb R)\ge D_0(W;\mathbb R)=q_W=\prod_{i\omega_k\in W}t_k$, $t_k=\left|\frac{k+\kappa-x}{k+\kappa+x}\right|\in(0,1)$. Como
$t_k=1-\frac pk+O(k^{-2})$ y $t_k^2=1-\frac{4\xi s_k}{(s_k+\xi)^2+y^2}$, $t_k$ es creciente para $k\ge k_0$. Entonces $q_W\ge\prod_{k<k_0}t_k\cdot\prod_{k_0\le k<k_0+n}t_k=q_{k_0+n}\ge c_1n^{-p}$ para $n\ge1$. Si además
$D_\varepsilon(W)\le M\,D_\varepsilon(\Omega_\beta)\le C_2ML^{-p}$, queda $n\ge(c_1/(C_2M))^{1/p}L$. $\square$

### Lema 1.5 (equilibrio con la restricción de la rejilla) `[DEM]`

Sean $\lambda=\frac\beta{2\pi}$ (densidad de $\Omega_\beta$), $\Lambda>0$, $\omega_*=\frac{2\Lambda}\beta$ y
$$\rho(\omega)=\begin{cases}\lambda,&0<\omega\le\omega_*,\\[2pt]\frac{2\lambda}\pi\arcsin\frac{\omega_*}{\omega},&\omega>\omega_*,\end{cases}\qquad k(y,\omega)=\log\left|\frac{y+\omega}{y-\omega}\right|.$$
Entonces $v(y):=\int_0^\infty k(y,\omega)\rho(\omega)\,d\omega$ cumple $v=\Lambda$ en $[\omega_*,\infty)$ y $v(y)=2\lambda\int_0^y\operatorname{arccosh}\frac{\omega_*}u\,du<\Lambda$ en $(0,\omega_*)$. Además $\int_{\omega_*}^\infty\frac{\rho(\omega)}{\lambda\omega}\,d\omega=\log2$.

*Demostración.* Sea $\rho$ extendida como función impar. $v'(y)=-\mathrm{p.v.}\!\int_{\mathbb R}\frac{\rho(\omega)}{y-\omega}d\omega$. La función $A(\zeta)=\frac{2\lambda}\pi\arcsin\frac{\omega_*}\zeta$ es analítica en $\mathbb C_+$ (el arcoseno lo es en $\mathbb C_-$), es $O(1/|\zeta|)$ en $\infty$ y logarítmica en $0$; está en
$H^2(\mathbb C_+)$. Como $\arcsin(s-i0)=\frac\pi2-i\operatorname{arccosh}s$ para $s>1$, en $\mathbb R$ se tiene $\operatorname{Re}A=\rho$, $\operatorname{Im}A=-\frac{2\lambda}\pi\operatorname{arccosh}\frac{\omega_*}{|\omega|}$ si $|\omega|<\omega_*$ e $\operatorname{Im}A=0$ si no. En $H^2(\mathbb C_+)$, $\mathrm{p.v.}\!\int\frac{\operatorname{Re}A(\omega)}{y-\omega}d\omega=\pi\operatorname{Im}A(y)$. Luego
$v'=2\lambda\operatorname{arccosh}(\omega_*/y)$ en $(0,\omega_*)$ y $v'=0$ después; $v(0)=0$, y $\int_0^1\operatorname{arccosh}\frac1u\,du=\int_0^1\frac{du}{\sqrt{1-u^2}}=\frac\pi2$ da $v(\omega_*)=\pi\lambda\omega_*=\Lambda$. La última integral es $\frac2\pi\int_0^1\frac{\arcsin u}udu=\log2$. $\square$

### Lema 1.6 (muestreo de una densidad dentro de la rejilla) `[DEM]`

Sea $\rho:(0,\infty)\to[0,\lambda]$ medible, $M(\omega)=\int_0^\omega\rho$, $X>0$ e $I=\{k\ge0:\ \omega_k\le X,\ \lfloor M(\omega_{k+1})\rfloor>\lfloor M(\omega_k)\rfloor\}$. Entonces $n_I(\omega)=\#\{k\in I:\omega_k\le\omega\}$ cumple $|n_I-M|\le2$ en $[0,X]$; $I$ contiene todo $k$ con $\rho=\lambda$ en $(\omega_k,\omega_{k+1})$, $\omega_k\le X$; si $f\ge0$ es monótona en $J=[c,d]\subset[0,X]$,
$\bigl|\sum_{k\in I,\,\omega_k\in J}f(\omega_k)-\int_Jf\rho\bigr|\le8\max(f(c),f(d))$. Sea ahora $\kappa_0(y,\omega)$ igual a $k(y,\omega)$ o a $\log\bigl|\frac{\sqrt y+\sqrt\omega}{\sqrt y-\sqrt\omega}\bigr|$ (creciente en $\omega<y$ y decreciente en $\omega>y$). Uniformemente en $k$, $X$ y $\rho$,
$$\sum_{j\in I,\ j\ne k}\kappa_0(\omega_k,\omega_j)=\int_0^X\kappa_0(\omega_k,\omega)\rho(\omega)\,d\omega+O(\log(2+\omega_k)).\tag{1.7}$$

*Demostración.* Cada celda tiene $M$-masa $\le1$, así que las partes enteras crecen a lo sumo $1$ y, para $\omega\in[\omega_k,\omega_{k+1})$, $n_I(\omega)=\lfloor M(\omega_{k+1})\rfloor-\lfloor M(\omega_0)\rfloor$, con $M(\omega_0)\le1$; de ahí la primera cota. La segunda es sumación por partes. Para (1.7) se aplica esta a los dos lados de $\omega_k$, a distancia $\ge h=\frac{2\pi}\beta$, donde
$\kappa_0\le\log(C(1+\omega_k))$, y se añade $\int_{|\omega-\omega_k|<h}\kappa_0\rho=O(\log(2+\omega_k))$. $\square$

### Teorema 1F (límite exacto) `[DEM]`

Para todo $z_*=E_0+i\eta\in\mathbb C_+\setminus\Omega_\beta$, con $p=\frac{\beta\eta}\pi$, $x=\frac\beta{2\pi}(\eta-iE_0)$,
$$\boxed{\ \lim_{\varepsilon\to0}\Bigl(\log\frac1\varepsilon\Bigr)^{p}\,\pi\eta\,\Delta_\varepsilon(\Omega_\beta;\mathbb R)=\Bigl(\frac\pi2\Bigr)^{p}\left|\frac{\Gamma(\kappa+x)}{\Gamma(\kappa-x)}\right|\ }$$
Además $\limsup_\varepsilon L^p\pi\eta\Delta_\varepsilon(\Omega_\beta;S)$ no supera ese valor para ningún $S\subset\mathbb R$ cerrado, y lo alcanza asintóticamente una regla afín explícita.

*Demostración.* Dado $\Lambda$, sean $\rho$ la del Lema 1.5, $I$ la del Lema 1.6 y $W_I=\{i\omega_k\}_{k\in I}$.
1. *Valor de $q_I=|B_{W_I}(z_*)|$ cuando $\Lambda\to\infty$ y $X/\Lambda\to\infty$.* $I$ contiene los $k<N_*$ con $N_*=\lambda\omega_*+O(1)=\frac\Lambda\pi+O(1)$, que aportan $q_{N_*}\sim C_*N_*^{-p}$ (Lema 1.4). Para el resto, $\log\bigl|\frac{s-x}{s+x}\bigr|=-\frac ps+O(s^{-3})$ con $s=k+\kappa=\lambda\omega_k$, y por el Lema 1.6 la suma es
   $-p\int_{\omega_*}^X\frac{\rho}{\lambda\omega}d\omega+O(1/\omega_*)\to-p\log2$. Así $q_I\sim C_*\bigl(\frac{\pi}{2\Lambda}\bigr)^p$.
2. *Superior.* $\Lambda=L-C_1\log L$, $X=L^2$. Por (1.7) y $v\le\Lambda$, $\frac1{|B_I'(i\omega_k)|}=2\omega_k\exp\sum_{j\in I,j\ne k}k(\omega_k,\omega_j)\le e^{\Lambda+C\log L}$, con $C$ independiente de $C_1$; sumando, $R_I\le e^{\Lambda+C'\log L}$. Con $C_1=C'+1$, $\varepsilon R_I\to0$. Los Lemas 1.1 y 1.2 dan $D_\varepsilon\le q_I(1+\varepsilon R_I)$, y $\Lambda\sim L$.
3. *Inferior.* $\Lambda=L+C_2\log L$, $X=L^4$, $\tau=L^{-1/2}$, $B=B_{W_I}e^{i\tau z}$ en el Lema 1.3. En los nodos de $I$ la diferencia de transformadas es $0$. Sea $k\notin I$; entonces $\omega_k>\omega_*-h$. Si $\omega_k\le2L^{3/2}$, (1.7), $v(\omega_k)\ge\Lambda-O(1)$ y $\int_X^\infty k\rho\le C\omega_k\omega_*/X\to0$ dan $|B(i\omega_k)|\le e^{-\Lambda+C\log L}$. Si
   $\omega_k>2L^{3/2}$, $|B(i\omega_k)|\le e^{-\tau\omega_k}\le\varepsilon^2$. En ambos casos, para $C_2$ grande, $\frac{4\eta|B|}{(1-|B|^2)\eta^2}\le2\varepsilon$: el par es admisible, y $D_\varepsilon\ge q_Ie^{-\tau\eta}\sim q_I$. $\square$

*Consecuencias.* (i) El Teorema 1C queda contenido en 1F con mejores constantes ($\frac2e<\frac\pi2<\log(3+2\sqrt2)$), pero 1B conserva interés por ser no asintótico. (ii) En 1E la conclusión vale para **todo $M>1$**, con $cL\le N_M(\varepsilon)\le C_ML$: en el paso 2 se toma $X=T\Lambda$, y el paso 1 da $q_I\le(1+O(1/T))^pC_*\bigl(\frac\pi{2\Lambda}\bigr)^p(1+o(1))$.

### 1.7 Qué no dice el Teorema 1

* **El límite exacto exige $S=\mathbb R$.** Para $S=[-R,R]$ con $R\ge c_0L$ la cota inferior vale con una constante no óptima (1.8.3). Con $R$ fijo y $\varepsilon\to0$ la ley cambia (régimen B1). El ajuste con $R=100$ es `[NUM]`.
* **1F es asintótico.** La convergencia es lenta, con error relativo $O(\log L/L)$: con $\beta=5$, $\eta=1$ y $\varepsilon=10^{-14}$, el valor certificado es todavía $1{,}31$ veces el límite `[NUM]`. Para $\varepsilon$ concreto se usa 1B.
* **Modelo de ruido.** 1B supone $|y_k-G(i\omega_k)|\le\varepsilon$ para todo $k$. Los pesos polinómicos (1.8.2) y el ruido aleatorio (1.8.4) no cambian el límite 1F.
* **Frecuencia bosónica cero:** $z=0\in S$ no es un dato admisible del modelo y se excluye.

### 1.8 Añadidos de la Fase 5

Notación de la prueba de 1F: $I$, $W_I$, $q_I$, $\Lambda$, $X$, $\tau$.

**1.8.1 Par extremal con parámetro $s$** `[DEM]` `[LEAN]`. En el Lema 1.3 se toma $\Theta=s\lambda Bb$ con $0<s<1$. Entonces $|\Theta|\le s$ en el semiplano cerrado, $H_\pm$ son continuas en la frontera, no hace falta el paso 2 (no hay masa en $\infty$) y las medidas tienen densidad
$\operatorname{Re}H_\pm$ respecto de la medida armónica de $z_*$. La conclusión es la misma con $\frac{sq}{\pi\eta}$ en lugar de $\frac q{\pi\eta}$; se hace $s\to1$ al final.

**1.8.2 Pesos en el ruido** `[DEM]`. Si el ruido en $i\omega_k$ está acotado por $\varepsilon\theta_k$ con $(1+\omega_k)^{-m}\le\theta_k\le(1+\omega_k)^m$, 1F vale igual.
*Demostración.* En el paso 2 de 1F los pesos aportan un factor $\le(1+X)^m=e^{O(\log L)}$, que se absorbe en $C_1$. En el paso 3, $\theta_k\ge cL^{-3m/2}$ si $\omega_k\le2L^{3/2}$, que se absorbe en $C_2$; y si $\omega_k>2L^{3/2}$, $|B(i\omega_k)|\le\varepsilon e^{-\tau\omega_k/2}$ con
$(1+\omega_k)^me^{-\tau\omega_k/2}\to0$ uniformemente. $\square$
*Bosones.* Si $A(\omega)\,\mathrm{sgn}\,\omega\ge0$, $d\mu=\frac{A(\omega)}\omega d\omega$ es positiva y $G(i\omega_k)-G(0)=i\omega_kG_\mu(i\omega_k)$: un error uniforme en $G$ es un error con peso $1/\omega_k$ en $G_\mu$.

**1.8.3 Banda finita** `[DEM]`. *Para todo $c_0>0$ hay $c,\varepsilon_0>0$ con $D_\varepsilon(\Omega_\beta;[-R,R])\ge cL^{-p}$ si $\varepsilon\le\varepsilon_0$ y $R\ge c_0L$.* Cierra A10 de la auditoría.
*Demostración.* Por monotonía, $R=c_0L$. Sean $S=[-R,R]$, $\zeta(z)=\frac1R(z-\sqrt{z^2-R^2})$ la aplicación conforme de $\hat{\mathbb C}\setminus S$ en el disco, $b_u=\frac{\zeta-\zeta(u)}{1-\overline{\zeta(u)}\zeta}$ y
$$G=2\eta\,\zeta^m\prod_{k<N}b_{i\omega_k}b_{-i\omega_k}\cdot\frac{b_{z_*}b_{\bar z_*}}{(z-z_*)(z-\bar z_*)},\qquad N=\lceil L\rceil,\quad m\in\{m_0,m_0+1\},\quad m_0=\lceil2L/\operatorname{arsinh}\tfrac{2\pi}{\beta c_0}\rceil .$$
$G$ es analítica fuera de $S$, real en $\mathbb R\setminus S$, $O(z^{-2})$ en $\infty$ y $|G_\pm(t)|=2\eta/|t-z_*|^2$ en $S$; por Cauchy es la transformada de una medida real $\sigma$ en $S$ de masa total $0$ y norma $\le2$. Se anula en los $N$ primeros nodos; en los demás $|\zeta(i\omega_k)|^m\le e^{-m\operatorname{arsinh}(2\pi/\beta c_0)}\le\varepsilon^2$.
En $z_*$: $|\zeta(z_*)|=1-\frac\eta R+O(R^{-2})$ y $m=O(R)$, luego $|\zeta(z_*)|^m\ge c$; el último factor tiene módulo $\to\frac1{4\eta^2}$. Para el producto,
$P_\omega=g_S(\cdot,i\omega)+g_S(\cdot,-i\omega)-\log\bigl|\frac{z+i\omega}{z-i\omega}\bigr|$ es armónica y acotada en $\mathbb C_+$, nula en $S$ y $\le\frac{2\omega}R$ en $\mathbb R\setminus S$; Poisson da $P_\omega(z_*)\le C\omega/R^2$ y $\sum_{k<N}P_{\omega_k}(z_*)\le C$. Así el producto es $\ge cq_N\ge cL^{-p}$.
Al pasar de $m_0$ a $m_0+1$, $G(z_*)$ se multiplica por $\zeta(z_*)=-i+O(1/R)$, de modo que para uno de los dos $|\operatorname{Im}G(z_*)|\ge\frac12|G(z_*)|$. $\square$

**1.8.4 Ruido aleatorio** `[DEM]`. *Sea $y_k=G_\mu(i\omega_k)+\varepsilon\theta_k\xi_k$ y $\ell_\varepsilon=\frac{C_*}{2\pi\eta}\bigl(\frac\pi{2L}\bigr)^p$. Si $\mathbb E|\xi_k|^2\le1$, la regla de 1F tiene error cuadrático medio $\le(1+o(1))\ell_\varepsilon$ para toda $\mu$. Si las $\xi_k$ son gaussianas complejas circulares
independientes con $\mathbb E|\xi_k|^2=1$, todo estimador medible tiene error medio absoluto $\ge(1-o(1))\ell_\varepsilon$ para alguna $\mu\in\mathcal P(\mathbb R)$.*
*Demostración.* Superior: el error es una parte determinista $\le\frac{q_I}{2\pi\eta}$ más una suma de norma $L^2$ $\le\varepsilon\sum\theta_k|a_k|=o(q_I)$ (Minkowski). Inferior: para el par del paso 3 de 1F, $D^2=\sum_k|G_{\rho_+}-G_{\rho_-}|^2(i\omega_k)/(\varepsilon\theta_k)^2\to0$ si $C_2$ es grande: nulo en $I$,
$\le L^{2(C-C_2)}$ en otros $O(L^{3/2})$ índices y sumable con suma $\to0$ en el resto. La divergencia de Kullback–Leibler entre las dos leyes es $D^2$, la distancia en variación total es $\le D/\sqrt2$ (Pinsker), y el método de los dos puntos da error $\ge\frac12|\int F\,d(\rho_+-\rho_-)|(1-\frac D{\sqrt2})$ para una de las dos. $\square$

**1.8.5 Ventana continua con ruido aleatorio** `[DEM]`. Con $J$ datos gaussianos independientes en $\Omega$, la regla del Teorema 2 tiene error cuadrático medio $\le C\varepsilon^\gamma$ y todo estimador tiene error $\ge c(\varepsilon/\sqrt J)^\gamma$ en el peor caso: el par del Teorema 2 con $e^{-NV}\asymp\varepsilon/\sqrt J$ y el
método de los dos puntos. Con $J\asymp L$ queda un hueco de orden $L^{\gamma/2}$.

---

## §2. Teorema 2: ventana continua y espectro multibanda (Pilar A)

### 2.0 Planteamiento y enunciado

* $K=\bigcup_{k=1}^g[a_k,b_k]\subset\mathbb R$, intervalos compactos disjuntos no degenerados; $r_0\in\mathbb R\setminus K$; $S=\{r_0\}\cup K$; objetivo $F=\mathbf 1_{\{r_0\}}$ (continua en $S$), es decir $\mu(\{r_0\})$.
* $\Omega=\{i\omega:\omega_1\le\omega\le\omega_2\}$, $0<\omega_1<\omega_2\le\infty$. $E$ es la clausura de $\Omega\cup\bar\Omega$ en la esfera $\hat{\mathbb C}$: dos arcos si $\omega_2<\infty$, uno solo que pasa por $\infty$ si $\omega_2=\infty$.
* $D=\hat{\mathbb C}\setminus K$, con función de Green $g(z,\zeta)$. $w(z)$ es la medida armónica de $E$ en $D\setminus E$: $w=1$ en $E$, $w=0$ en $K$.
  $$\gamma:=w(r_0)\in(0,1).$$
* *Medida de equilibrio.* $\nu$ es el único múltiplo de masa $1$ de la medida de carga $\frac1{2\pi}(|\partial_{n_+}w|+|\partial_{n_-}w|)\,ds$ en $E$, y $V>0$ el factor correspondiente. Entonces
  $$\int g(z,\zeta)\,d\nu(\zeta)=V\,w(z)\qquad(z\in\hat{\mathbb C}),\tag{2.1}$$
  porque la diferencia es continua, no tiene salto de derivada normal en $E$ (luego es armónica en $D$ salvo quizá en los extremos de $E$, evitables por ser acotada) y se anula en $K$. $V$ es el módulo del condensador $(K,E)$: $2\pi/V$ es el flujo de $w$. $\nu$ es
  simétrica por conjugación.
* $L=\log(1/\varepsilon)$. $C,c>0$ son constantes que dependen solo de $(K,r_0,\Omega)$ y pueden cambiar de línea en línea.

> **Teorema 2** `[DEM]`. Para $0<\varepsilon\le\frac12$:
> **(a)** $c\,\varepsilon^\gamma\le\Delta_\varepsilon(\Omega;S)\le C\,\varepsilon^\gamma$.
> **(b)** Un diseño explícito $W_\varepsilon\subset\Omega$ con a lo sumo $\lceil L/(2V)\rceil$ frecuencias y una regla afín explícita (racional, Lema 2.4) cumplen $\Delta_\varepsilon(W_\varepsilon;S)\le C\varepsilon^\gamma$.
> **(c)** Hay $\kappa\in(0,1)$ tal que **todo** $W\subset\Omega$ finito cumple
> $$\Delta_\varepsilon(W;S)\ \ge\ c\,\varepsilon^{\gamma}\,\exp\bigl(\kappa\,(L-2V|W|)_+\bigr).$$
> En consecuencia, para cada $M$ suficientemente grande el menor número de frecuencias con $\Delta_\varepsilon(W)\le M\varepsilon^\gamma$ es $\dfrac{1}{2V}\log\dfrac1\varepsilon+O_M(1)$, y ningún diseño con $o(\log\frac1\varepsilon)$ frecuencias alcanza el orden $\varepsilon^\gamma$.

*Convenio.* La especificación escribe $M(\Omega,S)$ para la constante de compresión; aquí $M(\Omega,S)=\frac1{2V}$, que para $g=1$ es la $M$ de `BO_Big` (2.7).

### Lema 2.1 (uniformización por cuantiles) `[DEM]`

Sea $\sigma$ la medida del arcoseno en $[-1,1]$, $d\sigma=\frac{dx}{\pi\sqrt{1-x^2}}$.
*(Acotado)* Si $\omega_2<\infty$ hay $Z$ analítica en un entorno complejo de $[-1,1]$, inyectiva en él, con $Z'\ne0$, $Z([-1,1])=\Omega$ y $Z_*\sigma=2\nu|_\Omega$.
*(Semirrecta)* Si $\omega_2=\infty$ hay $Z$ meromorfa e inyectiva en un entorno de $[-1,1]$, con valores en $\hat{\mathbb C}$, con $Z([-1,1])=E$, $Z_*\sigma=\nu$, $Z(-x)=\overline{Z(x)}$ para $x$ real, y un único polo, simple, en $x=0$.

*Demostración.* Trabajamos en una carta local de la esfera. Junto a un punto interior del arco $E$ (analítico), $w$ se extiende analíticamente desde cada lado por reflexión, y la densidad de $\nu$ es analítica real; es positiva por el lema de Hopf.
En un extremo $e$, sea $s$ la coordenada con $z-e=c_0s^2$ que lleva el complemento local del arco al semiplano $\operatorname{Im}s>0$ y el arco al eje real, con sus dos lados en $s>0$ y $s<0$. $w(s)$ es armónica en un semidisco y vale $1$ en el diámetro: se extiende por
reflexión, y $a(s)=|\partial_nw|$ es analítica real y positiva en $s=0$ (Hopf). La carga del arco es $\propto(a(s)+a(-s))\,ds$, $s>0$, con densidad par. Luego la fracción de masa $t(s)$ desde $e$ es analítica e **impar** en $s$ con $t'(0)>0$; $s$ es analítica impar en $t$,
y $z=e+c_0s^2$ es analítica **par** en $t$, con segunda derivada no nula. Así, la función cuantil $t\mapsto z(t)$, $t\in[0,1]$, se extiende a una función analítica real en $\mathbb R$, par y de periodo $2$. Una función analítica par de periodo $2\pi$ en $\theta=\pi t$ es función
analítica de $x=\cos\theta$ en un entorno de $[-1,1]$; esa función es $Z$, y $Z_*\sigma$ es la masa de cuantiles. $Z'\neq0$: en el interior porque $dz/dt\ne0$; en $\pm1$ porque la segunda derivada en $t$ no se anula. Con $Z$ inyectiva en $[-1,1]$ y $Z'\ne0$, es inyectiva en un entorno.
La simetría $Z(-x)=\overline{Z(x)}$ es la de $\nu$; entonces $x=0$ corresponde a $\infty$, y el polo es simple porque $Z$ es un difeomorfismo local con valores en la esfera. $\square$

*Nodos.* Dado $n\ge1$: en el caso acotado, $m=n$, $x_j=\cos\frac{(2j-1)\pi}{2n}$, $z_j=Z(x_j)$, $1\le j\le n$. En la semirrecta, $m=2n$, $x_j=\cos\frac{(2j-1)\pi}{4n}$; los $2n$ puntos $Z(x_j)$ son $n$ pares conjugados, y $z_1,\dots,z_n$ son los de $\Omega$. En ambos casos el conjunto
$\mathcal Z_n=\{z_j,\bar z_j\}$ tiene $N=2n$ puntos finitos y distintos. Sea $|B_n(z)|=\exp\bigl(-\sum_{\zeta\in\mathcal Z_n}g(z,\zeta)\bigr)$ (uniforme, aunque $B_n$ pueda no serlo).

### Lema 2.2 (discretización con error exponencialmente pequeño) `[DEM]`

Uniformemente cuando $n\to\infty$:
(i) para $x\in[-1,1]$, $|B_n(Z(x))|=e^{-NV}\,|2T_m(x)|\,\bigl(1+O(e^{-cn})\bigr)$, con $T_m$ el polinomio de Chebyshev;
(ii) en compactos de $\hat{\mathbb C}\setminus E$, $|B_n(z)|=e^{-NV\,w(z)}\bigl(1+O(e^{-cn})\bigr)$;
(iii) $\lim_{x\to x_j}\frac{|B_n(Z(x))|}{|x-x_j|}=\frac{2m\,e^{-NV}}{\sqrt{1-x_j^2}}\bigl(1+O(e^{-cn})\bigr)$.

*Demostración.* *Cuadratura.* Si $f$ es analítica y acotada en una elipse de Bernstein fija, $f=\sum_l\hat f_lT_l$ con $|\hat f_l|\le C\rho^{-l}$, y $\frac1m\sum_{j}f(x_j)-\int f\,d\sigma=\sum_{k\ge1}(-1)^k\hat f_{2km}$, de tamaño $O(\rho^{-2m})$.
*Núcleo.* Sea $\Gamma(x,y)=g(Z(x),Z(y))+\log|x-y|$. Es analítica real en un entorno de $[-1,1]^2$: fuera de la diagonal lo es $g$; cerca de ella, $g(z,\zeta)+\log|z-\zeta|$ (en cartas) es continua en el par (es $\int\log|z-t|\,d\omega_\zeta(t)$ más una función de $\zeta$) y armónica en cada variable, luego anula el laplaciano total y es analítica
real, y $\log\bigl|\frac{Z(x)-Z(y)}{x-y}\bigr|$ también lo es por ser $Z$ inyectiva con $Z'\ne0$. Por compacidad, la extensión en $y$ vale en una elipse fija para todo $x$.
Como $\prod_j(x-x_j)=2^{1-m}T_m(x)$ y $\int\log|x-y|\,d\sigma(y)=-\log2$ en $[-1,1]$,
$$\sum_jg(Z(x),Z(x_j))=\sum_j\Gamma(x,x_j)-\log|2T_m(x)|+m\log2=m\!\int\!g(Z(x),Z(y))\,d\sigma(y)-\log|2T_m(x)|+O(me^{-cm}).$$
En la semirrecta $m=N$, $Z_*\sigma=\nu$ y (2.1) da $m\int g\,d\sigma=NV$. En el caso acotado $m\int g\,d\sigma=N\int_\Omega g\,d\nu$, y los nodos conjugados aportan $N\int_{\bar\Omega}g\,d\nu+O(me^{-cm})$, porque $g(Z(x),\overline{Z(y)})$ es analítica en $[-1,1]^2$; la suma es $NV$. Esto es (i). (iii) es (i) dividido por
$|x-x_j|$, con $|T_m'(x_j)|=m/\sqrt{1-x_j^2}$. (ii) es la misma cuadratura aplicada a $y\mapsto g(z,Z(y))$, analítica para $z\notin E$. $\square$

### Lema 2.3 (función de módulo constante por bandas con periodos enteros) `[DEM]`

Sea $\mathcal Z\subset D$ un conjunto finito, de $N$ puntos, simétrico por conjugación y con $r_0,\infty\notin\mathcal Z$. Existen $h$ analítica en $D$, reales $c_1,\dots,c_g$ con $\max c_k=0$, y $C_K$ (dependiente solo de $K$) tales que: los ceros de $h$ son los puntos de $\mathcal Z$, simples; $h(\bar z)=\overline{h(z)}$; $|h|$ es
continua hasta $K$ y vale $e^{c_k}$ en $[a_k,b_k]$; y
$$e^{-C_K}\,|B|\le|h|\le|B|\le1\ \text{ en }D,\qquad |B|=e^{-\sum_{\zeta\in\mathcal Z}g(\cdot,\zeta)}.$$

*Demostración.* Sean $\omega_k$ la medida armónica de $[a_k,b_k]$ en $D$ y $v_c=\sum_kc_k\omega_k$. Se busca $\log|h|=\log|B|+v_c$. El conjugado armónico de $\log|B|+v_c$ varía al rodear $[a_k,b_k]$ en $-2\pi\bigl(\sum_\zeta\omega_k(\zeta)+P_k(c)\bigr)$, con $P$ lineal, $\sum_kP_k=0$ y
$\sum_kc_kP_k(c)=\pm\frac1{2\pi}\int_D|\nabla v_c|^2$. El núcleo de $P$ son los $c$ constantes, así que $P$ es sobreyectiva sobre $\{\sum P_k=0\}$, con inversa acotada (módulo constantes) por una constante de $K$. Como $\sum_k\sum_\zeta\omega_k(\zeta)=N$, redondeando las sumas parciales se obtienen enteros $M_k$ con
$\sum M_k=N$ y $|M_k-\sum_\zeta\omega_k(\zeta)|\le1$. Se resuelve $P_k(c)=M_k-\sum_\zeta\omega_k(\zeta)$ y se normaliza $\max c_k=0$; entonces $-C_K\le c_k\le0$ y, por el principio del máximo, $-C_K\le v_c\le0$. Los periodos del argumento son múltiplos de $2\pi$, y $h$ es uniforme.
$|h(\bar z)|=|h(z)|$ por simetría de los datos, de modo que $\overline{h(\bar z)}=\lambda h(z)$ con $|\lambda|=1$; multiplicando $h$ por una constante unimodular para que $h(r_0)\in\mathbb R\setminus\{0\}$, $\lambda=1$. $\square$

*Observaciones.* Para $g=1$, $M_1=N$, $c_1=0$ y $h$ es un producto de Blaschke. Para $g\ge2$, pedir $c=0$ obligaría a que las sumas de medidas armónicas fuesen enteras (Pell–Abel); aquí no hace falta. Los $\le g$ ceros parásitos de las construcciones clásicas se cambian por las constantes $c_k$, acotadas.

*Valores frontera.* Con la coordenada local $s$ del Lema 2.1, $\log|h|-c_k$ se anula en el eje real, y $h$ se extiende analíticamente en $s$ por reflexión. Luego $h$ tiene valores frontera $h_\pm$ a ambos lados de $K$, continuos hasta los extremos, y $h_-=\overline{h_+}$.

### Lema 2.4 (regla racional explícita) `[DEM]`

Sea $h$ la del Lema 2.3 y $h=h(\infty)+\sum_kh^{(k)}$ su descomposición de Laurent–Cauchy, con $h^{(k)}$ analítica fuera de $[a_k,b_k]$ y nula en $\infty$. Entonces
$$R:=\frac1h+\sum_{k=1}^ge^{-2c_k}h^{(k)}\qquad\text{es racional, real en }\mathbb R,\qquad R(z)=R(\infty)+\sum_{\zeta\in\mathcal Z}\frac{1}{h'(\zeta)\,(z-\zeta)},$$
con $\sup_K|R|\le C_K$ y $\sup_{D}|R-\frac1h|\le C_K$.

*Demostración.* Sean $\Gamma_k$ contornos fijos y disjuntos alrededor de las bandas. Fuera de $\Gamma_k$, $h^{(k)}$ es una integral de Cauchy sobre un contorno interior a $\Gamma_k$, acotada por una constante de $K$ porque $|h|\le1$; dentro, $h^{(k)}=h-h(\infty)-\sum_{l\ne k}h^{(l)}$ también. Así $\|h^{(k)}\|_\infty\le C_K$, y con $|c_k|\le C_K$ salen las
dos cotas (en $K$, $|1/h_\pm|=e^{-c_k}$). En el interior de $[a_k,b_k]$, $\frac1{h_\pm}=\frac{\overline{h_\pm}}{|h_\pm|^2}=e^{-2c_k}h_\mp$, y $h^{(k)}_\pm=h_\pm-(\text{analítica})$, luego
$$\frac1{h_\pm}+e^{-2c_k}h^{(k)}_\pm=e^{-2c_k}(h_++h_-)-(\text{analítica})$$
no salta. $R$ es continua a través de las bandas, luego analítica allí (Morera), con singularidades evitables en los $2g$ extremos por ser acotada. Es meromorfa en $\hat{\mathbb C}$, con los polos simples de $1/h$. La simetría es la de $h$. $\square$

### 2.5 Demostración de (a)-superior y (b)

*Ceros.* En el caso acotado, $\mathcal Z=\mathcal Z_n$. En la semirrecta se quita de $\mathcal Z_n$ el par de mayor frecuencia, $\pm x_*$ con $x_*=\min|x_j|=\sin\frac{\pi}{4n}$ ($n\ge2$); quedan $n-1$ frecuencias. Sea $h$ la del Lema 2.3 para $\mathcal Z$.

*Residuos:* $\sum_{\zeta\in\mathcal Z}\frac1{|h'(\zeta)|}\le Ce^{NV}$. Acotado: $|h'(z_j)|\,|Z'(x_j)|\ge e^{-C_K}\frac{2me^{-NV}}{\sqrt{1-x_j^2}}(1+o(1))\ge c\,m\,e^{-NV}$ por el Lema 2.2(iii); hay $2m$ términos y $|Z'|\le C$. Semirrecta: quitar el par multiplica $|B_n|$ por
$e^{g(\cdot,Z(x_*))+g(\cdot,Z(-x_*))}$, que en $Z(x)$ es comparable a $|x^2-x_*^2|^{-1}$ (pues $e^{-\Gamma}$ está acotada por arriba y por abajo), y $|x_j^2-x_*^2|\le x_j^2$. Con $|Z'(x_j)|\le C/x_j^2$ (polo simple),
$$\frac1{|h'(\zeta_j)|}\le|Z'(x_j)|\cdot\frac{C\,|x_j^2-x_*^2|\,e^{NV}}{m}\le\frac{C\,e^{NV}}m .$$

*Valor en $r_0$.* $|h(r_0)|\le|B(r_0)|\le Ce^{-NV\gamma}$ por el Lema 2.2(ii) (el par quitado solo cuesta un factor acotado, porque $g(r_0,\cdot)$ es acotada en $E$). Luego $|R(r_0)|\ge ce^{NV\gamma}-C_K$.

*Regla.* $R/R(r_0)$ vale $1$ en $r_0$, y en $K$ es $\le C_K/|R(r_0)|$. Como $R(r)=R(\infty)-\operatorname{Re}\sum_j\frac{2/h'(z_j)}{z_j-r}$ para $r$ real, el Lema 1.1(ii) da
$$\tfrac12\Delta_\varepsilon(\{z_j\};S)\le E_\varepsilon\le\frac{1}{|R(r_0)|}\Bigl(C_K+\varepsilon\sum_{\zeta\in\mathcal Z}\frac1{|h'(\zeta)|}\Bigr)\le\frac{C\,(1+\varepsilon e^{NV})}{c\,e^{NV\gamma}-C_K}.$$
Con $n=\lceil L/(2V)\rceil$, $\varepsilon^{-1}\le e^{NV}\le e^{2V}\varepsilon^{-1}$, y el miembro derecho es $\le C\varepsilon^\gamma$ para $\varepsilon\le\varepsilon_0$. Para $\varepsilon_0\le\varepsilon\le\frac12$ basta $\Delta\le1$ (aumentando $C$). $\square$

### 2.6 Demostración de (a)-inferior

Sea $h$ la del Lema 2.3 para $\mathcal Z_n$ completo, $\varphi(z)=\frac{1}{(z-r_0)\sqrt{(z-a_1)(z-b_1)}}$ (raíz analítica fuera de $[a_1,b_1]$ y $\sim z$ en $\infty$) y $G=c_0\,h\,\varphi$, $c_0>0$. $G$ es analítica en $D\setminus\{r_0\}$, real en $\mathbb R\setminus S$, $O(z^{-2})$ en $\infty$, y sus valores frontera en $K$
son integrables ($|h|\le1$, y singularidades $|t-a_1|^{-1/2},|t-b_1|^{-1/2}$). La fórmula de Cauchy, contrayendo contornos alrededor de $K$, da
$$G(z)=\int\frac{d\sigma(t)}{z-t},\qquad\sigma=m\,\delta_{r_0}-\tfrac1\pi\operatorname{Im}G_+(t)\,dt|_K,\qquad |m|=\frac{c_0|h(r_0)|}{\sqrt{(r_0-a_1)(r_0-b_1)}} .$$
$\sigma$ es real, $\sigma(S)=\lim zG(z)=0$, y $\|\sigma\|\le C c_0$; se fija $c_0$ (independiente de $n$) con $\|\sigma\|\le2$. Por el paso 1 de la prueba del Lema 0.1, $\sigma$ (o $-\sigma$) es diferencia de dos probabilidades en $S$. En $E$, $\varphi$ es acotada, y por los Lemas 2.2(i) y 2.3, $|G|\le C|B_n|\le C_1e^{-NV}$.
Con $n=\lceil(L+\log C_1)/(2V)\rceil$ (tomando $C_1\ge1$), $|G_\sigma|\le\varepsilon\le2\varepsilon$ en $\Omega$, y
$$\Delta_\varepsilon(\Omega;S)\ge|m|\ge c\,|B_n(r_0)|\ge c\,e^{-NV\gamma}\ge c\,\varepsilon^\gamma ,$$
para $\varepsilon$ pequeño por el Lema 2.2(ii), y para $\varepsilon\le\frac12$ por monotonía en $\varepsilon$, reduciendo $c$. $\square$

### 2.7 Demostración de (c)

Sean $W\subset\Omega$, $|W|=n$, $N=2n$ y $\Delta=\Delta_\varepsilon(W;S)$. Si $\Delta\ge\frac12$ basta $\kappa\le\gamma$ y $c\le\frac12$. Sea $\Delta<\frac12$.
1. *Regla casi óptima.* Por el Lema 0.1 ($S$ compacto) hay $c_*\in\mathbb R$ y $\gamma_j$ con $\|F-c_*-\operatorname{Re}\sum_j\frac{\gamma_j}{z_j-\cdot}\|_{C(S)}+\varepsilon\sum|\gamma_j|\le\Delta$ (el ínfimo es $\Delta/2>0$, por (a)). Sea $P(z)=c_*+\frac12\sum_j\bigl(\frac{\gamma_j}{z_j-z}+\frac{\bar\gamma_j}{\bar z_j-z}\bigr)$ y $\hat P=P/\Delta$. Entonces
   $|\hat P(r_0)|\ge\frac1{2\Delta}$, $|\hat P|\le1$ en $K$, y la suma de los módulos de los residuos es $\le1/\varepsilon$. Evaluando en un punto de $K$, $|c_*|/\Delta\le1+\frac{1}{\varepsilon\operatorname{dist}(K,\Omega)}\le\frac C\varepsilon$.
2. *Dos mayorantes.* Sea $u=\log|\hat P|$ y $U=\sum_{\zeta\in W\cup\bar W}g(\cdot,\zeta)$. $u-U$ es subarmónica en $D$ (los polos son a lo sumo simples) y $\le0$ en $K$: $u\le U$. Por otra parte, en $D'=D\setminus E$,
   $$u(r_0)\le\int_Eu\,d\omega,\tag{2.2}$$
   con $\omega$ la medida armónica desde $r_0$ en $D'$ restringida a $E$ (ambos lados sumados), de masa $\gamma$. *Justificación:* el único obstáculo son los polos $\zeta_1,\dots,\zeta_N\in E$, donde $u$ no está acotada por arriba.
   Fuera de ellos $u$ es continua (con valores en $[-\infty,\infty)$) hasta $\partial D'$, y cerca de $\zeta_j$, $u\le C'+\log\frac1{|z-\zeta_j|}$ ($C'$ puede depender de $\hat P$). Sea $s_j(z)=\int_{\partial D'}\min(1,|t-\zeta_j|)^{-1/4}d\omega_z(t)$: es armónica y positiva en $D'$,
   finita porque $\omega_z$ tiene densidad con singularidades a lo sumo $|t-e|^{-1/2}$. Si $\varrho=|z-\zeta_j|$ es pequeño, $\omega_z\{|t-\zeta_j|\le3\varrho\}\ge c$, por ser $E$ conexo cerca de $\zeta_j$, y $s_j(z)\ge c\varrho^{-1/4}$. Para $T,\delta>0$, la función
   $u-\int\max(u,-T)\,d\omega_z-\delta\sum_js_j$ es subarmónica en $D'$ y su límite superior es $\le0$ en todo punto de $\partial D'$ (en $\zeta_j$, porque $\varrho^{-1/4}$ domina a $\log\frac1\varrho$). Por el principio del máximo es $\le0$; se hace $\delta\downarrow0$ y $T\uparrow\infty$. Así $u(r_0)\le\int_{\partial D'}u\,d\omega_{r_0}$, y la parte de $K$ es $\le0$.
3. *Los residuos limitan $u$ en media.* Sea $u=L+p_+-q$ en $E$, con $p_+=(u-L)_+$, $q=(u-L)_-$. Afirmamos $\int_Ep_+\,d\omega\le C$ y $\int_Ep_+\,d\nu\le C$. En $z=it$, $\varepsilon\hat P$ es una constante acotada más dos sumas $\sum_j\frac{\alpha_j}{t-t_j}$ con $t_j$ real y $\sum|\alpha_j|\le1$. Para $\alpha_j>0$ la igualdad de Boole da
   $|\{t:|\sum\frac{\alpha_j}{t-t_j}|>\lambda\}|=\frac2\lambda\sum\alpha_j$; separando partes real, imaginaria y signos, $|\{|\varepsilon\hat P|>\lambda\}|\le\frac C\lambda$ para $\lambda\ge C$. Las densidades de $\omega$ y $\nu$ respecto de $dt$ están en $L^{3/2}(dt)$: son $O(t^{-2})$ en $\infty$, y en los extremos, de tipo raíz inversa. Por Hölder,
   $\omega(A)+\nu(A)\le C|A|^{1/3}$, e $\int p_+\,d\omega=\int_0^\infty\omega\{\varepsilon|\hat P|>e^s\}ds\le C$; igual para $\nu$.
4. *Balance.* Las densidades de $\omega$ y de $\nu$ son comparables, $\omega\ge\kappa_0\nu$ con $\kappa_0>0$: en la coordenada $s$ del Lema 2.1 ambas son continuas y positivas hasta los extremos (Hopf). Integrando $u\le U$ contra $\nu$ y usando (2.1) con $w=1$ en $W\cup\bar W\subset E$,
   $$L-\int q\,d\nu\le\int_Eu\,d\nu\le\int_EU\,d\nu=\sum_{\zeta}V\,w(\zeta)=NV,$$
   es decir $\int q\,d\nu\ge(L-NV)_+$. Con (2.2) y 3,
   $$\log\frac1{2\Delta}\le u(r_0)\le L\gamma+C-\int q\,d\omega\le L\gamma+C-\kappa_0(L-2nV)_+ .$$
   Esto es (c) con $\kappa=\min(\kappa_0,\gamma)$; $\kappa_0\le\gamma<1$ porque $\omega(E)=\gamma$ y $\nu(E)=1$.
5. *Recuento.* Si $\Delta_\varepsilon(W)\le M\varepsilon^\gamma$, entonces $n\ge\frac{L}{2V}-C(M)$; (b) da $n\le\lceil\frac L{2V}\rceil$ para $M\ge C$. $\square$

### 2.8 El caso $g=1$ recupera el Teorema 13 de `BO_Big` `[DEM]`

Sean $r_0=0$, $K=[a,b]$ con $a>0$, $\Omega=\{i\omega:\omega\ge\omega_{\min}\}$. La sustitución $z=\omega_{\min}\sinh v$, $t=\tanh v=z/\sqrt{z^2+\omega_{\min}^2}$ lleva $\mathbb C\setminus E$ (banda $|\operatorname{Im}v|<\frac\pi2$) conformemente sobre $\hat{\mathbb C}\setminus\{t\in\mathbb R:|t|\ge1\}$, $K$ a $[t_a,t_b]\subset(0,1)$ y $0$ a $0$.
El dominio $D'$ se convierte en $\hat{\mathbb C}$ menos dos cortes reales, $[t_a,t_b]$ y $\{|t|\ge1\}\cup\{\infty\}$. La integral de $\frac{dt}{\sqrt{(1-t^2)(t_a-t)(t_b-t)}}$ lleva el semiplano superior a un rectángulo cuyos lados opuestos son los dos cortes; la medida armónica es la coordenada lineal entre ellos. Por tanto
$$\gamma=\frac{\int_0^{t_a}\frac{dt}{\sqrt{(1-t^2)(t_a-t)(t_b-t)}}}{\int_{-1}^{t_a}\frac{dt}{\sqrt{(1-t^2)(t_a-t)(t_b-t)}}}=\frac{F(\phi|\lambda)}{K(\lambda)},$$
con $\sin^2\theta=\frac{(t_a-t)(1+t_b)}{(t_b-t)(1+t_a)}$, que es la expresión de `BO_Big`. El rectángulo tiene lados en razón $K(1-\lambda):K(\lambda)$, y el flujo de $w$ es $2K(1-\lambda)/K(\lambda)=2\pi/V$; luego $\frac1{2V}=\frac{K(1-\lambda)}{2\pi K(\lambda)}=M$. $\square$

*Qué añade el Teorema 2 para $g=1$.* `BO_Big` 13(iii) da $n\ge\frac{\gamma}{2h(\omega_{\min})}L-C''$, menor que el número de su diseño. (c) da $n\ge\frac{L}{2V}-C$: su diseño es óptimo salvo un número acotado de frecuencias. (`BO_Big` lee $zG_\mu(z)$ en vez de $G_\mu(z)$. Eso no cambia ni $\gamma$ ni el recuento: $|zG_\sigma|\le2\varepsilon$ implica $|G_\sigma|\le2\varepsilon/\omega_{\min}$, y el par de 2.6 cumple también $|zG_\sigma|\le Ce^{-NV}$ en $E$ porque $G_\sigma=O(z^{-2})$. Que $\gamma/2h(\omega_{\min})<1/2V$ se ve en (2.1): $V\gamma=\int g(0,\zeta)\,d\nu<\max_Eg(0,\cdot)=h(\omega_{\min})$.)

### 2.9 Qué no dice el Teorema 2

* Las constantes $c,C,\kappa$ no son explícitas y degeneran si $\omega_1\to0$, si $r_0$ se acerca a $K$, si se cierra una brecha o si $K$ deja de ser acotado.
* La especificación pedía $\Omega$ compacto regular simétrico y $S_{\rm bg}$ compacto regular cualesquiera. Aquí se demuestra para $\Omega$ un segmento o semirrecta del eje imaginario y $S_{\rm bg}$ una unión finita de intervalos. El caso general **no se demuestra**.
* No se afirma que $\varepsilon^{-\gamma}\Delta_\varepsilon$ converja; los datos de la Fase 1 oscilan.

---

## §3. Teorema 3: masa aislada y rejilla de Matsubara con brecha (Pilar B)

### 3.0 Planteamiento y enunciado

$S=\{0\}\cup K$, $F=\mathbf 1_{\{0\}}$; $\Omega_\beta$, $\omega_k$, $\lambda=\frac\beta{2\pi}$, $h_0=\frac{2\pi}\beta$ como en §1. $L=\log\frac1\varepsilon$, $D=\hat{\mathbb C}\setminus\bar K$ con función de Green $g_K$. Las constantes dependen de $K,\beta,\kappa$.

> **Teorema 3** `[DEM]`. Para $0<\varepsilon\le\frac12$:
> **(A) Espectro acotado.** Si $K\subset\mathbb R\setminus\{0\}$ es unión finita de intervalos compactos y $g_\infty=g_K(0,\infty)$,
> $$\log\frac1{\Delta_\varepsilon(\Omega_\beta;S)}=g_\infty\,\frac{L}{\log L}\Bigl(1+\frac{\log\log L+O(1)}{\log L}\Bigr)\qquad(\varepsilon\to0).$$
> Lo realizan las primeras $N(\varepsilon)\sim\frac{L}{2\log L}$ frecuencias, y todo $W\subset\Omega_\beta$ con $n$ elementos cumple $\Delta_\varepsilon(W;S)\ge c\,e^{-2g_\infty n}$.
> **(B) Semirrecta.** Si $K=[a,\infty)$, $a>0$,
> $$c\,\exp\Bigl(-\sqrt{\tfrac{8a\beta}{\pi}L}\Bigr)\le\Delta_\varepsilon(\Omega_\beta;S)\le C\,\exp\Bigl(-\sqrt{\tfrac{8a\beta}{\pi}L}\Bigr).$$
> **(C) Brecha a ambos lados.** Si $K=(-\infty,-a]\cup[a,\infty)$, $a>0$,
> $$c\,L^{-\beta a/\pi}\le\Delta_\varepsilon(\Omega_\beta;S)\le C\,L^{-\beta a/\pi}.$$

En los tres casos la rejilla de Matsubara destruye la ley de potencias $\varepsilon^\gamma$ del Teorema 2. (C) tiene el mismo exponente que el Teorema 1 con la semianchura de la brecha $a$ en el papel de $\eta$.

### Lema 3.1 (equilibrio con restricción en la semirrecta) `[DEM]`

Sean $\Lambda>0$, $\omega_*=\frac{4\Lambda}{\pi\beta}$, $\rho(\omega)=\lambda$ en $(0,\omega_*]$ y $\rho(\omega)=\lambda\bigl(1-\sqrt{1-\omega_*/\omega}\bigr)$ en $(\omega_*,\infty)$, y $\kappa_0(y,\omega)=\log\bigl|\frac{\sqrt y+\sqrt\omega}{\sqrt y-\sqrt\omega}\bigr|$. Entonces $v(y)=\int_0^\infty\kappa_0(y,\omega)\rho(\omega)d\omega$ vale $\Lambda$ en $[\omega_*,\infty)$ y
$2\pi\lambda\int_0^{\sqrt y}\sqrt{\omega_*-\eta^2}\,d\eta<\Lambda$ en $(0,\omega_*)$. Además $\int_0^\infty\omega^{-1/2}\rho\,d\omega=\pi\lambda\sqrt{\omega_*}$.

*Demostración.* Con $y=\eta^2$, $\omega=w^2$, $v=\int_0^\infty\log\bigl|\frac{\eta+w}{\eta-w}\bigr|\varphi(w)dw$, $\varphi(w)=2w\rho(w^2)=2\lambda\bigl(w-\sqrt{(w^2-w_*^2)_+}\bigr)$, $w_*=\sqrt{\omega_*}$. $A(\zeta)=2\lambda\bigl(\zeta-\sqrt{\zeta^2-w_*^2}\bigr)$ está en $H^2(\mathbb C_+)$, con $\operatorname{Re}A$ igual a la extensión impar de $\varphi$ e
$\operatorname{Im}A=-2\lambda\sqrt{(w_*^2-w^2)_+}$ en $\mathbb R$. Como en el Lema 1.5, $\frac{dv}{d\eta}=-\pi\operatorname{Im}A=2\pi\lambda\sqrt{(w_*^2-\eta^2)_+}$, y $v(\omega_*)=2\pi\lambda\cdot\frac{\pi\omega_*}4=\Lambda$. La última integral es $\int_0^\infty\frac{\varphi(w)}wdw=2\lambda w_*\bigl[1+\int_1^\infty(1-\sqrt{1-t^{-2}})dt\bigr]=2\lambda w_*\cdot\frac\pi2$. $\square$

### 3.2 Regla y par dual comunes a (B) y (C)

*Aplicación conforme.* $D$ es simplemente conexo. En (B), $s(z)=\sqrt{a-z}$; en (C), $s(z)=\sqrt{\frac{a-z}{a+z}}$: ambas llevan $D$ sobre $\{\operatorname{Re}s>0\}$ y cumplen $s(\bar z)=\overline{s(z)}$. $g_K(z,\zeta)=\log\bigl|\frac{s(z)+\overline{s(\zeta)}}{s(z)-s(\zeta)}\bigr|$.
Para $I$ finito, $h_I(z)=\prod_{k\in I}b_{i\omega_k}b_{-i\omega_k}$, $b_\zeta(z)=\frac{s(z)-s(\zeta)}{s(z)+\overline{s(\zeta)}}$: real en $\mathbb R\setminus K$, $h_I(0)=\exp\bigl(-2\sum_Ig_K(0,i\omega_k)\bigr)>0$, y en los dos bordes de $K$, $|h_I|=1$, $h_{I,-}=\overline{h_{I,+}}$.

*Regla.* $R=h_I+\frac1{h_I}$. En $K$, $R_\pm=2\operatorname{Re}h_{I,+}$: no salta, y $|R|\le2$. Como en el Lema 2.4, $R$ es racional, con polos simples en $\pm i\omega_k$ de residuo $1/h_I'$, y finita en $\infty$. $R/R(0)$ vale $1$ en $0$ y es $\le2h_I(0)$ en $K$; por el Lema 1.1(ii),
$$\Delta_\varepsilon(\Omega_\beta;S)\le2h_I(0)\Bigl(2+\varepsilon\sum_{\zeta}\frac1{|h_I'(\zeta)|}\Bigr).\tag{3.1}$$
$\frac1{|h_I'(i\omega_k)|}=\frac{2\operatorname{Re}s_k}{|s'(i\omega_k)|}\exp\Bigl(\sum_{\zeta\ne i\omega_k}g_K(i\omega_k,\zeta)\Bigr)$, $s_k=s(i\omega_k)$. El prefactor es $O((1+\omega_k)^2)$ y $g_K(i\omega_k,-i\omega_k)=O(1)$.

*Par dual.* Sean $\psi$ analítica en $D$, real en $\mathbb R\setminus K$, con $\operatorname{Re}\psi>0$, y $\varphi$ con polo simple en $0$: en (B), $\psi=\sqrt{a-z}$, $\varphi=\frac1{z\sqrt{a-z}}$; en (C), $\psi=\sqrt{a^2-z^2}$, $\varphi=\frac1{z\sqrt{a^2-z^2}}$. Sea $G=c_0h_Ie^{-\psi}\varphi$. $G=O(|z|^{-3/2})$ en $\infty$ y sus valores frontera son integrables en $K$
con norma $\le Cc_0$ (pues $|h_Ie^{-\psi}|\le1$); la fórmula de Cauchy da $G=G_\sigma$ con $\sigma=m\delta_0-\frac1\pi\operatorname{Im}G_+dt|_K$ real, $m=c_0h_I(0)e^{-\psi(0)}|\operatorname{Res}_0\varphi|$, $\sigma(S)=0$ (la integral en $|z|=r$ es $O(r^{-1/2})$). Con $c_0$ fijo y pequeño, $\|\sigma\|\le2$, y $\varphi$ es acotada en $\Omega_\beta$. Luego
$$\bigl|h_Ie^{-\psi}\bigr|\le\varepsilon\ \text{en }\{i\omega_k\}_{k\notin I}\ \Longrightarrow\ \Delta_\varepsilon(\Omega_\beta;S)\ge c\,h_I(0).\tag{3.2}$$

### 3.3 Demostración de (B)

$I$ es la del Lema 1.6 para la $\rho$ del Lema 3.1.
1. *Núcleo.* Sea $k_a(y,\omega)=g_K(iy,i\omega)+g_K(iy,-i\omega)$. Para $a=0$, $s=\sqrt{-z}$ y un cálculo directo da $k_0(y,\omega)=\kappa_0(y,\omega)$. Por monotonía del dominio, $k_a\ge\kappa_0$. Recíprocamente, $P(z)=\sum_{j\in I,\pm}[g_a-g_0](z,\pm i\omega_j)$ es armónica y acotada en $\mathbb C\setminus[0,\infty)$, nula en $[a,\infty)$, y en $[0,a]$ vale
   $\sum g_a(x,\pm i\omega_j)\le C\sum_{j\in I}\omega_j^{-1/2}\le C\sqrt\Lambda$. La medida armónica de $[0,a]$ desde $iy$ es $\le Cy^{-1/2}$ para $y\ge\omega_0$ (núcleo de Poisson del semiplano en $\sqrt{-z}$). Por tanto
   $$0\le P(i\omega_k)\le C\sqrt{\Lambda/\omega_k}.\tag{3.3}$$
2. *Valor en $0$.* $2g_a(0,i\omega)=q(\omega):=\log\frac{u+\sqrt a}{u-\sqrt a}$, $u=\sqrt{\tfrac12(\sqrt{a^2+\omega^2}+a)}$: decreciente en $\omega$, con singularidad logarítmica en $0$, y $q(\omega)=2\sqrt2\sqrt{a/\omega}+O(\omega^{-3/2})$. Por el Lema 1.6, y porque $\int_X^\infty\omega^{-1/2}\rho\le C\Lambda X^{-1/2}$,
   $$\log\frac1{h_I(0)}=\sum_{k\in I}q(\omega_k)=2\sqrt{2a}\int_0^\infty\omega^{-1/2}\rho\,d\omega+O(1)=\sqrt{\tfrac{8a\beta}\pi\Lambda}+O(1)\qquad\text{si }X\ge\Lambda^2 .\tag{3.4}$$
3. *Superior.* $\Lambda=L-C_1\log L$, $X=L^2$. Por (1.7) y (3.3), $\sum_{\zeta\ne i\omega_k}g_a(i\omega_k,\zeta)\le v(\omega_k)+C\sqrt{\Lambda/\omega_k}+C\log L$. Si $\omega_k\ge\omega_*/2$, es $\le\Lambda+C\log L$; si $\omega_k<\omega_*/2$, $v(\omega_k)\le(1-c)\Lambda$ y también. Con $C_1$ grande, $\varepsilon\sum\frac1{|h_I'|}\le1$, y (3.1), (3.4) dan la cota, pues $\sqrt{\Lambda}=\sqrt L+o(1)$.
4. *Inferior.* $\Lambda=L+C_2\log L$, $X=L^4$. Sea $k\notin I$, luego $\omega_k>\omega_*-h_0$. Si $\omega_k\le2L^2$: $\log\frac1{|h_I|}\ge\sum_{j\in I}\kappa_0(\omega_k,\omega_j)\ge v(\omega_k)-\int_X^\infty\kappa_0\rho-C\log L\ge\Lambda-C\log L\ge L$, porque la cola es $\le C\sqrt{\omega_k}\,\omega_*X^{-1/2}\le C$. Si $\omega_k>2L^2$: $\operatorname{Re}\psi(i\omega_k)\ge\sqrt{\omega_k/2}\ge L$. Se aplica
   (3.2), y (3.4). Los $\varepsilon$ no pequeños se cubren cambiando $c,C$. $\square$

La regla usa $|I|=O(L\log L)$ frecuencias.

### 3.4 Demostración de (C)

$I$ es la del Lema 1.6 para la $\rho$ del Lema 1.5 ($\omega_*=2\Lambda/\beta$).
1. *Núcleo.* Sea $k_a(y,\omega)=g_K(iy,i\omega)+g_K(iy,-i\omega)$. En $\mathbb C_+$, $g_K(z,\zeta)\ge g_{\mathbb R}(z,\zeta)$, luego $k_a\ge k$. $P(z)=\sum_{j\in I}\bigl[g_K(z,i\omega_j)+g_K(z,-i\omega_j)-g_{\mathbb R}(z,i\omega_j)\bigr]$ es armónica y acotada en $\mathbb C_+$, nula en $K$, y en $[-a,a]$ es $\le C\sum_{j\in I}\frac1{\omega_j}\le C\log\Lambda$. Luego $0\le P\le C\log\Lambda$.
2. *Valor en $0$.* La aplicación $z\mapsto\frac z{a+\sqrt{a^2-z^2}}$ lleva $D$ al disco y $0$ a $0$; así $g_K(0,i\omega)=\operatorname{arcsinh}\frac a\omega$. Con $2\operatorname{arcsinh}\frac a\omega=\frac{2a}\omega+O(\omega^{-3})$ y el Lema 1.6,
   $$\log\frac1{h_I(0)}=\sum_{k\in I}2\operatorname{arcsinh}\frac a{\omega_k}=2a\lambda\log\omega_*+2a\int_{\omega_*}^X\frac{\rho}{\omega}d\omega+O(1)=\frac{\beta a}\pi\log\Lambda+O(1).$$
3. *Superior.* $\Lambda=L-C_1\log L$, $X=L^2$: por (1.7) y 1, el exponente de $\frac1{|h_I'|}$ es $\le\Lambda+C\log L$; se concluye con (3.1).
4. *Inferior.* $\Lambda=L+C_2\log L$, $X=L^4$. Para $k\notin I$ y $\omega_k\le2L$, $\log\frac1{|h_I|}\ge v(\omega_k)-o(1)-C\log L\ge L$; para $\omega_k>2L$, $\operatorname{Re}\psi=\sqrt{a^2+\omega_k^2}\ge L$. Se aplica (3.2). $\square$

### 3.5 Demostración de (A)

Sea $E_\beta=\{i\omega:|\omega|\ge\omega_0\}\cup\{\infty\}$, compacto en $D$. En $E_\beta^2$, $g_K(z,\zeta)=-\log\bigl|\frac1z-\frac1\zeta\bigr|+O(1)$.
1. *Valor en $0$.* $g_K(0,i\omega)=g_K(0,-i\omega)$, y $g_K(0,\cdot)$ es armónica en $\infty$; la parte par en $1/\omega$ da $g_K(0,i\omega)=g_\infty+O(\omega^{-2})$. Para **todo** $J\subset\mathbb N_0$ finito, $\sum_{k\in J}2g_K(0,i\omega_k)=2g_\infty|J|+O(1)$, uniformemente en $J$.
2. *Par.* Sea $h$ la función del Lema 2.3 para $\mathcal Z=\{\pm i\omega_k\}_{k\in J}$, $|J|=n$, y $G=c_0h\varphi$ como en 2.6 (con $r_0=0$). Se anula en los nodos de $J$, y su masa en $0$ es $\ge c\,e^{-2g_\infty n}$. Eso prueba la cota para todo $W$, incluso con $\varepsilon=0$. Para $\Omega_\beta$, sea $J=\{0,\dots,N-1\}$: si $k\ge N$,
   $$|h(i\omega_k)|\le e^{CN}\prod_{j<N}\Bigl|\frac1{\omega_j^2}-\frac1{\omega_k^2}\Bigr|\le e^{CN}\prod_{j<N}\omega_j^{-2}\le e^{-2N\log N+C'N}.$$
   Si $2N\log N-C''N\ge L$, $\Delta_\varepsilon(\Omega_\beta;S)\ge c\,e^{-2g_\infty N}$.
3. *Regla.* Con $J=\{0,\dots,N-1\}$ y el Lema 2.4, falta acotar los residuos:
   $$\frac1{|h'(i\omega_k)|}\le e^{CN}\omega_k^2\cdot\omega_k\prod_{j<N,j\ne k}\frac{\omega_j^2\omega_k^2}{|\omega_k^2-\omega_j^2|}\le e^{2N\log N+C'N},$$
   porque $\prod_j\omega_j^2\le e^{2N\log N+CN}$, $\omega_k^{2N}\le e^{2N\log N+CN}$ y $\prod_{j\ne k}|\omega_k^2-\omega_j^2|=h_0^{2(N-1)}\,k!\,(N-1-k)!\prod_{j\ne k}(k+j+2\kappa)\ge e^{2N\log N-CN}$ ($k!(N-1-k)!\ge2^{-N}(N-1)!$). Si $2N\log N+C''N\le L$, $\Delta_\varepsilon\le Ce^{-2g_\infty N}$, como en 2.5.
4. *Conclusión.* Las dos condiciones dan $N=\frac L{2(\log N+O(1))}$ con $\log N=\log L-\log\log L+O(1)$, es decir, $2N=\frac L{\log L}\bigl(1+\frac{\log\log L+O(1)}{\log L}\bigr)$. $\square$

### 3.6 Qué no dice el Teorema 3

* En (B) y (C) las constantes $c,C$ no son óptimas ni explícitas, y no se afirma que haya límite. En (A) el error $O(1)/\log L$ en el exponente no se reduce; la fórmula con $\operatorname{cap}$ de la Fase 1 lo hace, y sigue siendo `[CONJ]`.
* La ley completa $U(L)$ de la Fase 1, que incluye el cruce en $L_c=\pi a\beta/2$, sigue siendo `[CONJ]` como descripción uniforme en $\beta$. (B) solo prueba su comportamiento cuando $L\to\infty$ con $a\beta$ fijo: en $\beta=20$ y $50$ los datos de la Fase 1 ($\varepsilon\ge10^{-10}$) aún no están en ese régimen.
* Semirrecta con varias bandas, $K=[a,b]\cup[c,\infty)$, u otras masas aisladas: no se demuestra.

### Proposición 3.7 (cota explícita para cualquier número de bandas fuera de una brecha) `[DEM]` `[LEAN]`

Sean $a>0$, $K\subset\{r\in\mathbb R:|r-r_0|\ge a\}$ **cualquiera**, $S=\{r_0\}\cup K$, $F=\mathbf 1_{\{r_0\}}$, y nodos $r_0+i\omega_j$, $j\in J$ finito, con $\omega_j>0$ distintos. Sean $\sigma_j=\sqrt{a^2+\omega_j^2}$ y $q=\prod_{j\in J}\frac{\sigma_j-a}{\sigma_j+a}$. Para todo $\varepsilon\ge0$,
$$\Delta_\varepsilon\le\frac2{q+q^{-1}}\Bigl(2+\varepsilon\sum_{j\in J}\frac{4\sigma_j^2}{\omega_j}\prod_{i\ne j}\Bigl|\frac{\sigma_j+\sigma_i}{\sigma_j-\sigma_i}\Bigr|\Bigr)\le2q\,(2+\varepsilon\,\cdots),$$
y lo mismo si se dispone de más nodos.

*Demostración.* Sea $B(s)=\prod_j\frac{s-i\sigma_j}{s+i\sigma_j}$. Fracciones simples para $1/B(s)$ y $B(s)=1/B(-s)$, sumadas, dan
$$B(s)+\frac1{B(s)}=2-\sum_j\frac{4\sigma_j^2\,\pi_j}{s^2+\sigma_j^2},\qquad\pi_j=\prod_{i\ne j}\frac{\sigma_j+\sigma_i}{\sigma_j-\sigma_i}.$$
Con $s^2=(r-r_0)^2-a^2$ el denominador es $(r-r_0)^2+\omega_j^2$, y $\frac{-4\sigma_j^2\pi_j}{(r-r_0)^2+\omega_j^2}=\operatorname{Re}\frac{\rho_j}{z_j-r}$ con $\rho_j=-\frac{4i\sigma_j^2\pi_j}{\omega_j}$: el miembro derecho $R(r)$ es una regla afín en los datos. Si $r\in K$, $s$ es real, $|B(s)|=1$ y
$|R(r)|\le2$. Si $r=r_0$, $s=ia$ y $|R(r_0)|=q+q^{-1}$. La regla $R/R(r_0)$ y el Lema 1.1(ii) dan la cota. $\square$

*Observaciones.* Para $K=\{|r|\ge a\}$, $q=h_I(0)$ y es (3.1) con los residuos escritos: la usa la mitad superior de 3(C). No interviene ninguna función elíptica. Para $K$ con bandas asimétricas es válida pero no óptima: el exponente correcto es el del Teorema 2 o el de 3(A).

---

## §4. Dos proposiciones para datos matriciales

Quedan del Pilar C tras el recorte acordado al cerrar la Fase 1. Son consecuencias breves del Teorema 2 y no se presentan como teoremas principales. $\Omega=\{i\omega:\omega_1\le\omega\le\omega_2\}$, $0<\omega_1<\omega_2<\infty$. Para $K$ unión finita de intervalos compactos con
$0\notin K$, $\Delta^K_\varepsilon=\Delta_\varepsilon(\Omega;\{0\}\cup K)$ con objetivo $\mathbf 1_{\{0\}}$, y $\gamma(K)$ es su exponente (Teorema 2).

### Proposición 4.1 (el exponente salta con el ángulo entre proyecciones) `[DEM]` `[LEAN]` (las dos cotas para $\vartheta>0$)

Sean $K_1,K_2$ uniones finitas disjuntas de intervalos compactos, $0\notin K_1\cup K_2$, y $P_i=v_iv_i^*$ proyecciones de rango uno en $\mathbb C^2$ con ángulo $\vartheta\in[0,\frac\pi2]$, $|v_1^*v_2|=\cos\vartheta$. Modelo: $\Sigma=\mu_1P_1+\mu_2P_2$, $\mu_i\in\mathcal P(\{0\}\cup K_i)$, con $P_i$ conocidas; datos
$G_\Sigma$ en $\Omega$ con ruido $\varepsilon$ en norma de operador; objetivo $\operatorname{tr}\Sigma(\{0\})=\mu_1(\{0\})+\mu_2(\{0\})$. Sea $\Delta_\vartheta(\varepsilon)$ la ambigüedad. Entonces, si $\vartheta>0$,
$$\max_i\Delta^{K_i}_\varepsilon\le\Delta_\vartheta(\varepsilon)\le\Delta^{K_1}_{\varepsilon/\sin\vartheta}+\Delta^{K_2}_{\varepsilon/\sin\vartheta},\qquad\text{y}\qquad\tfrac12\Delta^{K_1\cup K_2}_{\varepsilon}\le\Delta_0(\varepsilon)\le2\Delta^{K_1\cup K_2}_{\varepsilon}.$$
Por tanto $\Delta_\vartheta(\varepsilon)\asymp_\vartheta\varepsilon^{\min(\gamma(K_1),\gamma(K_2))}$ para todo $\vartheta\in(0,\frac\pi2]$, mientras que $\Delta_0(\varepsilon)\asymp\varepsilon^{\gamma(K_1\cup K_2)}$, con $\gamma(K_1\cup K_2)<\min_i\gamma(K_i)$.

*Demostración.* Sean $\tau_i=\mu_i-\mu_i'$; el dato es $\|G_{\tau_1}(z)P_1+G_{\tau_2}(z)P_2\|\le2\varepsilon$. Si $w\perp v_2$ es unitario, $\|(\alpha P_1+\beta P_2)w\|=|\alpha||v_1^*w|=|\alpha|\sin\vartheta$ para $\alpha,\beta\in\mathbb C$; igual con los papeles cambiados. Así
$|G_{\tau_i}|\le2\varepsilon/\sin\vartheta$, y sale la cota superior. La inferior: $\tau_j=0$ para $j\ne i$. Si $\vartheta=0$ solo se observa $\tau=\tau_1+\tau_2$, con $\tau(S)=0$ y $\|\tau\|\le4$: $\tau/2$ es admisible para $K_1\cup K_2$ con ruido $\varepsilon/2$, de donde $\Delta_0(\varepsilon)\le2\Delta^{K_1\cup K_2}_{\varepsilon/2}$.
Recíprocamente, dada $\sigma$ admisible para $K_1\cup K_2$, sean $\tau_i=\frac12(\sigma|_{K_i}-\sigma(K_i)\delta_0)$: masa nula, $\|\tau_i\|\le\|\sigma\|\le2$, $\tau_1+\tau_2=\frac12\sigma$. Los órdenes salen del Teorema 2; la desigualdad estricta, del principio del máximo: al añadir $K_2$ baja la medida armónica de $\Omega\cup\bar\Omega$ en $0$. $\square$

*Alcance.* El salto es en $\varepsilon\to0$ con $\vartheta$ fijo. Para $\varepsilon$ dado, la cota superior degenera cuando $\sin\vartheta\sim\varepsilon$. Los datos de la Fase 1 cumplen las cotas, pero **no resuelven** el salto ($0{,}738$ frente a $0{,}713$).

*Testigo exacto $2\times2$* `[DEM]` `[LEAN]`. Sean $K_1=\{1\}$, $K_2=\{2,3\}$, un solo nodo $z=i$ y $\varepsilon=0$. Con $v_1=(1,0)$, $v_2=(\frac35,\frac45)$ es $[P_1,P_2]\ne0$, $\sin\vartheta=\frac45$ y la ambigüedad es $0$. Con $P_1=P_2$ es exactamente $\frac1{15}$.
*Demostración.* $k_i(r)=-\frac{r+i}{r^2+1}$. Si $\vartheta>0$, $G_{\tau_1}(i)=G_{\tau_2}(i)=0$; en $\{0,1\}$, $\operatorname{Re}G_{\tau_1}(i)=-\frac12\tau_1(1)=0$, y en $\{0,2,3\}$ las tres ecuaciones reales (masa, $\operatorname{Re}$, $\operatorname{Im}$) tienen determinante no nulo: $\tau_1=\tau_2=0$. Si $P_1=P_2$ solo se sabe
$G_{\tau_1+\tau_2}(i)=0$: el núcleo en $\{0,1,2,3\}$ es $t\,(1,-6,15,-10)$, con $t$ el valor del objetivo, y $\tau_2(\{2\})=15t\le1$. Lo alcanzan $\mu_1=\delta_0$, $\mu_1'=\frac35\delta_0+\frac25\delta_1$, $\mu_2=\delta_2$, $\mu_2'=\frac13\delta_0+\frac23\delta_3$. $\square$
Lo decisivo es que las proyecciones sean distintas; dos proyecciones ortogonales, que conmutan, también dan $0$. La no conmutatividad añade que ninguna base diagonaliza las dos a la vez, no un valor distinto.

### Proposición 4.2 (coste de medir solo $G_{12}$ en $\mathbb C_+$) `[DEM]`

Sean $S=\{0\}\cup K$, $\Sigma\in M^d_I(S)$, $d\ge2$, objetivo $\operatorname{Re}\Sigma_{12}(\{0\})$, y datos $G_{\Sigma,12}$ **solo** en $\Omega\subset\mathbb C_+$, con error $\varepsilon$. La ambigüedad es
$$\Delta^{12}_\varepsilon=\sup\{\operatorname{Re}\kappa(\{0\}):\ \kappa\ \text{medida compleja en }S,\ \kappa(S)=0,\ \|\kappa\|_{TV}\le2,\ |G_\kappa|\le2\varepsilon\text{ en }\Omega\}\asymp\varepsilon^{\gamma_+},$$
con $\gamma_+$ la medida armónica de $\Omega$ (sin $\bar\Omega$) en $0$ respecto de $\hat{\mathbb C}\setminus(K\cup\Omega)$, y $\gamma_+<\gamma(K)$. Con la matriz completa en $\Omega$ el orden es $\varepsilon^{\gamma(K)}$ (Proposición 0.6(i)): medir $G_{21}$ mejora el exponente.

*Demostración.* *Reducción.* $|\Sigma_{12}|\le\frac12(\Sigma_{11}+\Sigma_{22})$ como medidas, luego $\|\Sigma_{12}\|_{TV}\le1$, y las diferencias cumplen las tres condiciones. Recíprocamente, dada $\kappa$, sean $\kappa_0=\kappa/2$ y $\nu=|\kappa_0|+(1-\|\kappa_0\|)\delta_x$, $x\in K$; $\Sigma_\pm=\nu I\pm(\kappa_0e_1e_2^*+\bar\kappa_0e_2e_1^*)\succeq0$,
$\Sigma_\pm(S)=I$ y $(\Sigma_+-\Sigma_-)_{12}=\kappa$.
*Orden.* Se repite §2 con $E=\Omega$ y $N=n$ ceros $z_j=Z(x_j)$, sin conjugados: los Lemas 2.1 y 2.2 (un arco) valen igual, y el Lema 2.3 también, salvo $h(\bar z)=\overline{h(z)}$. Sea $h^*(z)=\overline{h(\bar z)}$. En $[a_k,b_k]$, $h^*_\mp=\overline{h_\pm}$ y $\frac1{h_\pm}=e^{-2c_k}h^*_\mp$, luego
$R=\frac1h+\sum_ke^{-2c_k}(h^*)^{(k)}$ es racional, con polos solo en los $z_j$, y $R(r)/R(0)$ da una regla lineal compleja $\kappa(\{0\})\approx\sum_j\gamma_jG_\kappa(z_j)$: si $\kappa$ es admisible, $|\kappa(\{0\})|\le\frac{2\sup_K|R|+2\varepsilon\sum|h'(z_j)|^{-1}}{|R(0)|}\le C\varepsilon^{\gamma_+}$, como en 2.5
(la constante $R(\infty)$ no contribuye porque $\kappa(S)=0$). El par de 2.6 funciona con densidad compleja $-\frac1{2\pi i}(G_+-G_-)$, multiplicando por una constante unimodular para que $\kappa(\{0\})>0$. Estricta: principio del máximo. $\square$
