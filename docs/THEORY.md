# THEORY — Demostraciones completas

Este documento contiene las demostraciones completas de todo enunciado etiquetado `[DEM]` en el
repositorio. Las etiquetas siguen la regla epistemológica 1 de la especificación:
`[DEM]` demostrado aquí paso a paso; `[CONOCIDO]` resultado clásico o de `BO_Big` (no se reivindica);
`[CONJ]` conjetura. La Fase 2 añadirá las secciones de los teoremas principales.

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

### Lema 0.1 (dualidad escalar; las reglas afines son óptimas) `[DEM]`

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

### Lema 0.4 (Colapso Escalar, paso C0) `[DEM]`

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

### Lema 1.1 (las dos mitades de la dualidad que no usan compacidad) `[DEM]`

(i) $E_\varepsilon(W;S)\ge\frac12\Delta_\varepsilon(W;S)$. (ii) Si $T(y)=c+\operatorname{Re}\sum_j\gamma_jy_j$ usa un número finito de nodos $z_j\in W$, entonces
$$\tfrac12\Delta_\varepsilon(W;S)\le E_\varepsilon(W;S)\le\sup_{r\in S}\Bigl|F(r)-c-\operatorname{Re}\sum_j\frac{\gamma_j}{z_j-r}\Bigr|+\varepsilon\sum_j|\gamma_j|.$$
*Demostración.* Los pasos 7 y 6 de la prueba del Lema 0.1 solo usan que $F$ y $k_{z_j}$ son acotadas y continuas y que $\mu(S)=1$. $\square$

### Lema 1.2 (regla explícita) `[DEM]`

Sea $W=\{z_1,\dots,z_N\}\subset\mathbb C_+$ de puntos distintos, $z_*\in\mathbb C_+\setminus W$, $q=q_W>0$. Existen $c\in\mathbb R$ y $\gamma\in\mathbb C^N$ con
$$\sup_{r\in\mathbb R}\Bigl|F(r)-c-\operatorname{Re}\sum_j\frac{\gamma_j}{z_j-r}\Bigr|\le\frac{q}{2\pi\eta},\qquad |\gamma_j|=\frac q{2\pi\eta}\,\frac{|z_j-\bar z_*|}{|z_j-z_*|\,|B_W'(z_j)|}.$$

*Demostración.* Sean $\alpha=\frac q{2\pi\eta}$, $\lambda=B_W(z_*)/q$ (unimodular) y $Q=\alpha\lambda/(B_Wb)$. Es racional, de igual grado en numerador y denominador, y sus polos son
$z_*,z_1,\dots,z_N$, simples por ser distintos. Luego $Q(r)=Q(\infty)+\frac{\varrho_*}{r-z_*}+\sum_j\frac{\varrho_j}{r-z_j}$ con
$$\varrho_*=\frac{\alpha\lambda}{B_W(z_*)\,b'(z_*)}=\frac{\alpha\cdot2i\eta}{q}=\frac i\pi,\qquad |\varrho_j|=\frac{\alpha}{|B_W'(z_j)||b(z_j)|},$$
porque $b'(z_*)=1/(z_*-\bar z_*)=1/(2i\eta)$. Para $r$ real, $r-\bar z_*=(r-E_0)+i\eta$ y
$\operatorname{Re}\frac{i/\pi}{r-z_*}=\operatorname{Re}\frac{i(r-\bar z_*)}{\pi|r-z_*|^2}=-\frac{\eta}{\pi|r-z_*|^2}=-F(r)$. Con $c=\operatorname{Re}Q(\infty)$ y $\gamma_j=-\varrho_j$,
$$F(r)-c-\operatorname{Re}\sum_j\frac{\gamma_j}{z_j-r}=-\operatorname{Re}Q(r),$$
y $|Q(r)|=\alpha$ en $\mathbb R$, porque $|B_W|=|b|=1$ allí. $\square$

### Lema 1.3 (par extremal) `[DEM]`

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

### Teorema 1A (valor exacto sin ruido) `[DEM]`

Para todo $W\subset\mathbb C_+$ finito,
$$\Delta_0(W;\mathbb R)=2E_0(W;\mathbb R)=\frac1{\pi\eta}\prod_{w\in W}\left|\frac{z_*-w}{z_*-\bar w}\right| .$$

*Demostración.* Si $z_*\in W$ ambos lados son $0$. Si no, ($\le$): Lemas 1.1(ii) y 1.2 con $\varepsilon=0$. ($\ge$): Lema 1.3 con $B=B_We^{i\tau z}$, $\tau>0$, que es interior y cumple $|B(E_0+iy)|\le e^{-\tau y}\to0$.
$G_{\rho_+}=G_{\rho_-}$ en $W$, así que $\Delta_0\ge\frac{q_We^{-\tau\eta}}{\pi\eta}$ para todo $\tau>0$; se hace $\tau\downarrow0$. Con 1.1(i) se obtiene también $E_0$. $\square$

*Alcance y prioridad.* Es la versión «peor caso» del radio del disco de Weyl en la interpolación de Nevanlinna–Pick, y es posible que sea folclore: `pendiente de cotejo en original`. No se reivindica como
novedad principal.

### Teorema 1B (cotas explícitas con ruido) `[DEM]`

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

### Lema 1.4 (asintótica de $q_N$ y crecimiento de $R_N$) `[DEM]`

(a) $q_N=\left|\frac{\Gamma(\kappa+x)}{\Gamma(\kappa-x)}\cdot\frac{\Gamma(N+\kappa-x)}{\Gamma(N+\kappa+x)}\right|$, luego $N^pq_N\to C_*:=\left|\frac{\Gamma(\kappa+x)}{\Gamma(\kappa-x)}\right|\in(0,\infty)$.
(b) $R_N\le K\,\frac{2\pi}\beta\,N^2(N+1)\,(1+\sqrt2)^{2N-1}$ con $K=\sup_k\frac{|i\omega_k-\bar z_*|}{|i\omega_k-z_*|}<\infty$.

*Demostración.* (a) $\left|\frac{z_*-i\omega_k}{z_*+i\omega_k}\right|=\left|\frac{-iz_*-\omega_k}{-iz_*+\omega_k}\right|=\left|\frac{k+\kappa-x}{k+\kappa+x}\right|$, pues $-iz_*=\eta-iE_0=\frac{2\pi}\beta x$. Se multiplica y se usa
$\Gamma(N+a)/\Gamma(N+b)\sim N^{a-b}$. $\kappa-x$ es polo de $\Gamma$ solo si $x=\kappa+m$ con $m\ge0$ entero, es decir, $z_*=i\omega_m$, excluido; $\operatorname{Re}(\kappa+x)>0$.
(b) $\frac1{|B_N'(i\omega_k)|}=2\omega_kP_k$, $P_k=\prod_{j<N,\,j\ne k}\frac{k+j+2\kappa}{|k-j|}$. Como $2\kappa\le2$,
$$P_k\le\frac{(N+k+1)!}{(k+1)!\,(2k+2)\,k!\,(N-1-k)!}=\frac{N+k+1}{2k+2}\binom{N+k}{k+1,\ k,\ N-1-k}.$$
Con $a=\sqrt2-1$ se tiene $a+a+a^2=1$, y el teorema multinomial da $\binom{N+k}{k+1,k,N-1-k}a^{k+1}a^{k}a^{2(N-1-k)}\le1$, esto es, el coeficiente es $\le a^{-(2N-1)}=(1+\sqrt2)^{2N-1}$ para todo $k$.
Además $\frac{N+k+1}{2k+2}\le\frac{N+1}2$ y $\omega_k\le\frac{2\pi}\beta N$. Se suman $N$ términos. $K<\infty$ porque el cociente tiende a $1$ y ningún denominador se anula. $\square$

### Teorema 1C (ley de estabilidad logarítmica) `[DEM]`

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

### Teorema 1E (número de frecuencias útiles) `[DEM]`

En las condiciones de 1C, sea $N_M(\varepsilon)$ el menor cardinal de $W\subset\Omega_\beta$ con $\Delta_\varepsilon(W;\mathbb R)\le M\,\Delta_\varepsilon(\Omega_\beta;\mathbb R)$. Para todo $M>\bigl(\frac e2\log(3+2\sqrt2)\bigr)^p$ existe $c=c(M)>0$ con
$$c\,L\ \le\ N_M(\varepsilon)\ \le\ \frac{L}{\log(3+2\sqrt2)}\qquad(\varepsilon\ \text{pequeño}),$$
y la cota inferior vale para todo $M\ge1$. La superior la realizan las primeras frecuencias.

*Demostración.* *Superior.* La regla de 1B(a) solo usa $N$ frecuencias; con la $N$ de la prueba de 1C, $L^pD_\varepsilon(W)\le C_*(\log(3+2\sqrt2)/(1-\delta))^p+o(1)$, menor que $M\,C_*(2/e)^p(1-o(1))$ para $\delta$ pequeño.
*Inferior.* Sea $|W|=n$. Por monotonía en $\varepsilon$ y 1A, $D_\varepsilon(W;\mathbb R)\ge D_0(W;\mathbb R)=q_W=\prod_{i\omega_k\in W}t_k$, $t_k=\left|\frac{k+\kappa-x}{k+\kappa+x}\right|\in(0,1)$. Como
$t_k=1-\frac pk+O(k^{-2})$ y $t_k^2=1-\frac{4\xi s_k}{(s_k+\xi)^2+y^2}$, $t_k$ es creciente para $k\ge k_0$. Entonces $q_W\ge\prod_{k<k_0}t_k\cdot\prod_{k_0\le k<k_0+n}t_k=q_{k_0+n}\ge c_1n^{-p}$ para $n\ge1$. Si además
$D_\varepsilon(W)\le M\,D_\varepsilon(\Omega_\beta)\le C_2ML^{-p}$, queda $n\ge(c_1/(C_2M))^{1/p}L$. $\square$

### 1.5 Qué no dice el Teorema 1

* **La cota inferior exige $S=\mathbb R$.** Para $S=[-W,W]$ solo se afirma la superior; con $W$ fijo y $\varepsilon\to0$ la ley cambia (régimen B1). El ajuste con $W=100$ es `[NUM]`.
* **Las constantes de 1C no coinciden:** su cociente es $\bigl(\frac e2\log(3+2\sqrt2)\bigr)^p\approx2{,}40^{\,p}$. El límite exacto, si existe, queda `[CONJ]`; el problema de equilibrio con restricción sugiere cuál es.
* **Modelo de ruido:** $\varepsilon$ acota $|y_k-G(i\omega_k)|$ de forma absoluta y uniforme en $k$. Con otro peso cambian las constantes; un ruido relativo $\propto1/\omega_k$ exige repetir 1B.
* **Frecuencia bosónica cero:** $z=0\in S$ no es un dato admisible del modelo y se excluye.
