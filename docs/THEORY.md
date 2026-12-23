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
