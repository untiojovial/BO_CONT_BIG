# FASE 4 — Protocolo de experimentos

Este documento se congela **antes** de las corridas finales. `experiments/phase4/FREEZE.json` guarda su SHA-256 y el de todo el código que interviene (`experiments/phase4/*.py`,
`src/herglotzor/*.py`); los scripts se niegan a correr en modo `final` si algo ha cambiado, y cada resultado lleva dentro el SHA-256 de este protocolo. Cualquier cambio posterior exige una
enmienda fechada en `docs/PHASE4_RESULTS.md`, nunca una edición silenciosa de este fichero.

## 1. Qué se quiere saber

Los teoremas están demostrados en `docs/THEORY.md`; ningún experimento los prueba. Los experimentos responden a cuatro preguntas:
1. ¿Se ven las leyes asintóticas en tamaños realistas, y con qué constantes?
2. ¿Cuánto gana, y dónde **no** gana, la regla minimax frente a los métodos habituales?
3. ¿Qué aporta medir la matriz completa?
4. ¿Coinciden las fórmulas con cálculos independientes a 40 cifras o más?

Etiquetas: `[ARB]` encierro certificado en aritmética de bolas; `[NUM]` numérico. Notación: $\Delta$ es la ambigüedad y $\Delta/2$ el error minimax (Lema 0.1).

## 2. Reglas comunes

* **Configuración.** Los parámetros finales están en `CONFIG["final"]` de `experiments/phase4/common.py`, también congelado. Semilla: 20261223, con un subflujo por banco y por caso.
* **Piloto.** Antes de congelar se han hecho corridas piloto con **otros** espectros, temperaturas, anchuras, ángulos y semilla (`CONFIG["pilot"]`), para medir tiempos, depurar y elegir umbrales. No son evidencia y no se versionan.
  Los parámetros finales no se han ejecutado antes de congelar, salvo dos configuraciones del banco 4 que ya estaban en la Fase 1 ($[1,5]$ con $[1,\infty)$ y $\pm[1,2]$ con $[1,4]$).
* **Ruido.** Acotado, $|\text{ruido}_k|\le\varepsilon$, uniforme en el disco salvo que se diga otra cosa. Es el modelo de los teoremas. No se estudia ruido gaussiano ni correlacionado.
* **Certificados.** Toda ambigüedad que se cite lleva cota superior e inferior certificadas `[ARB]`; si falta alguna se dice.
* **Criterios.** Los evalúa `experiments/phase4/summarise.py`, congelado. Un criterio no cumplido se publica como no cumplido.
* **Ejecución.** `experiments/phase4/run.sh final`.

## 3. Banco 1 — aislante multibanda con pico de Kondo ($g=2$)

$S=\{0\}\cup[a_1,b_1]\cup[a_2,b_2]$, objetivo: el peso $Z=\mu(\{0\})$. Datos en la ventana continua $\{i\omega:\omega_1\le\omega\le\omega_2\}$.

| Caso | Bandas | Ventana | $Z$ | $\varepsilon$ |
|---|---|---|---|---|
| `half_filled` | $[-3,-1]\cup[1,3]$ | $[0{,}5,\,6]$ | 0,2 | $10^{-2},\dots,10^{-12}$ |
| `doped` | $[-3{,}5,-1{,}5]\cup[0{,}8,\,2{,}8]$ | $[0{,}5,\,6]$ | 0,2 | $10^{-2},\dots,10^{-12}$ |

Se calcula $\Delta_\varepsilon$ de la ventana y su cociente con la ambigüedad de estos diseños:
* `equilibrium`: $n=\lceil L/2V\rceil+1$ frecuencias en los cuantiles de la medida de equilibrio (Teorema 2);
* `uniform`, `log`: el mismo $n$, equiespaciadas o geométricas, con los extremos incluidos;
* `dense_uniform`, `dense_log`: barridos de 200 frecuencias;
* `explicit_rule`: la regla racional explícita del Teorema 2 con $\lceil L/2V\rceil$ frecuencias, sin optimizar.

Además, 1000 datos ruidosos por $\varepsilon$ con bandas semielípticas, para comprobar la cobertura del intervalo certificado.

*Alcance.* El pico de Kondo se modela como una masa puntual de posición conocida; en un sistema real tiene anchura finita. El modelo de Hubbard entra solo por la forma del espectro: no se resuelve ningún modelo microscópico.

## 4. Banco 2 — rejilla de Matsubara

Objetivo: $A_\eta(E_0)=\int\frac{\eta/\pi}{(r-E_0)^2+\eta^2}\,d\mu(r)$ en 17 energías. Datos: las $N=32$ primeras frecuencias fermiónicas; $\varepsilon\in\{10^{-2},10^{-4},10^{-6}\}$; 200 realizaciones de ruido.

| Espectro | $S$ | $\beta$ | $\eta$ | Contenido |
|---|---|---|---|---|
| `bw` | $[-12,12]$ | 10 | 0,4 | Breit–Wigner en 0,8 de anchura 0,5, cortada a $S$ |
| `hubbard` | $[-4,4]$ | 20 | 0,3 | dos semielipses, centros −1,8 y 2,2, semianchura 1, pesos 0,45 y 0,55 |
| `qcd` | $[0{,}3,\,3]$ | 48 | 0,08 | estado estable en 0,45 (peso 0,35), umbral de dos partículas en 0,6 con factor $\sqrt{1-(0{,}6/r)^2}$, resonancia en 0,75 y continuo |

**Métodos, y qué sabe cada uno:**

| Método | Usa $S$ | Usa $\mu(S)=1$ | Usa $\mu\ge0$ | Parámetro |
|---|---|---|---|---|
| `minimax` (este trabajo) | sí | sí | no hace falta (Prop. 0.5) | ninguno |
| `minimax_wide` | solo $S\subset[-100,100]$ | sí | no hace falta | ninguno |
| `bg_worst_case`: Backus–Gilbert | sí | sí | no | $\lambda$ que minimiza **su propia** cota de peor caso |
| `bg_balanced`: Backus–Gilbert | sí | sí | no | $\lambda$ que iguala residuo $L^2$ y ruido |
| `tikhonov` | sí | sí | no | discrepancia de Morozov con factor 1,2 |
| `projection`: datos causales más próximos (mínimos cuadrados no negativos) | sí | sí | sí | ninguno |
| `pick`: Nevanlinna–Pick | no | no | sí | centro del disco de Weyl con el mayor bloque inicial de datos que pasa el test de Pick |

Son implementaciones propias y mínimas de cada **idea**, no los programas publicados. En particular `pick` no es el algoritmo de ningún artículo concreto, y `projection` solo recoge el paso de proyección. No se compara con MaxEnt ni con métodos bayesianos o de aprendizaje.

**Medidas:** (a) semianchura certificada; (b) error cuadrático medio con ruido aleatorio; (c) error sobre el **par menos favorable** con el dato en el punto medio, donde ningún estimador puede bajar de $\Delta/2$.

**Predicción registrada.** La regla minimax está hecha para (a) y (c). En (b) **no se espera que gane**: los pilotos ya mostraron a Backus–Gilbert y a la proyección con menor error medio. Se publicará el orden que salga.

*Alcance.* En QCD en retículo los datos son correladores en tiempo euclídeo con ruido correlacionado; aquí solo se imita la forma del espectro.

## 5. Banco 3 — función de Green $2\times2$ con bandas rotadas

$\Sigma=\mu_1P_1+\mu_2P_2$, $\mu_i\in\mathcal P(\{0\}\cup S_i)$, $S_1=[1,2]$, $S_2=[-2{,}5,-1{,}25]$, ventana $i[1,4]$. $P_i$ son proyecciones de rango uno conocidas a ángulo $\vartheta\in\{\pi/2;\,0{,}3;\,0{,}05\}$; la primera forma $0{,}2$ rad con el primer orbital.
Objetivo: $\operatorname{tr}\Sigma(\{0\})$. Ruido $\le\varepsilon$ en norma de operador, $\varepsilon=10^{-2},\dots,10^{-12}$. Se comparan tres usos de los datos:
* `full`: matriz completa; cota superior de la Proposición 4.1;
* `diagonal`: $G_{11}$ y $G_{22}$ a la vez, conociendo las $P_i$. Está para separar lo que aportan los elementos no diagonales de lo que aporta **conocer la estructura**;
* `channel`: $G_{11}$ y $G_{22}$ por separado, cada una con soporte $S_1\cup S_2$.

Control: programa cónico para la ambigüedad verdadera con $\varepsilon=10^{-1},\dots,10^{-4}$, en malla y doble precisión `[NUM]`. Monte Carlo con $\vartheta=0{,}6$ y pesos $(0{,}25;\,0{,}1)$, 500 realizaciones. Aparte, el peso no diagonal
$\operatorname{Re}\Sigma_{12}(\{0\})$ con $G_{12}$ solo en la semiventana superior frente a la matriz completa (Proposición 4.2).

*Alcance.* Proyecciones conocidas y rango uno. Si no se conocen, este banco no dice nada.

## 6. Banco 4 — tabla de verificación

Cada fila compara dos cálculos independientes de la misma cantidad: exponentes $\gamma$ y constantes $V$ (integrales elípticas frente a la ecuación de Symm; donde no hay forma cerrada, dos resoluciones del mismo método, y se dice), constantes $C_*$ y
del Teorema 1F (funciones Gamma frente a producto extrapolado), identidades de potencial (Lemas 1.5 y 3.1), residuos (fórmula frente a integral de contorno) y brechas primal–dual `[ARB]` con $\varepsilon=10^{-4}$ y $10^{-8}$ en seis problemas.

*Exclusión decidida en el piloto.* La ventana continua con espectro **simétrico** no entra en la tabla de brechas: el sistema de optimalidad es degenerado y el solver se queda en unas 33 cifras. En su lugar van dos ventanas genéricas.

## 7. Criterios

| Clave | Criterio |
|---|---|
| B1.1 | Todas las ambigüedades del banco 1 certificadas |
| B1.2 | Pendiente de $\log\Delta$ frente a $\log\varepsilon$ a distancia $\le0{,}02$ de $\gamma$, y $\log(\Delta/\varepsilon^\gamma)$ en una franja de anchura $\le0{,}4$ |
| B1.3 | Diseño de equilibrio a factor $\le2$ de la ventana completa para todo $\varepsilon$ |
| B1.4 | Regla explícita a factor $\le6$ para todo $\varepsilon$ |
| B1.5 | Cobertura del 100 % |
| B2.1 | Cobertura del 100 % de los dos intervalos minimax |
| B2.2 | Ningún método baja de $\Delta/2$ en el par menos favorable (tolerancia $10^{-5}$) |
| B2.3 | La semianchura minimax no supera la mejor cota de Backus–Gilbert en ninguna energía |
| B2.4 | Sin umbral: orden de los métodos por error cuadrático medio |
| B3.1 | Valor del programa cónico entre las dos cotas de la Proposición 4.1 (holgura del 3 % por las mallas) |
| B3.2 | Pendientes para $\varepsilon\le10^{-6}$ a distancia $\le0{,}04$ de $\min\gamma(S_i)$ (`full`, `diagonal`) y de $\gamma(S_1\cup S_2)$ (`channel`) |
| B3.3 | `full` mejor que `channel` en $\varepsilon=10^{-12}$ para los tres ángulos; se informa del cruce |
| B3.4 | Cobertura del 100 % |
| B3.5 | Todas las ambigüedades escalares certificadas |
| B4.1 | Todas las filas con 40 cifras coincidentes o más |

La cobertura (B1.5, B2.1, B3.4) y B2.2 son consecuencia de los teoremas: si fallan, hay un error en el código o en la teoría y se detiene la fase. B1.2, B1.3, B1.4, B3.2 y B3.3 pueden fallar sin contradecir nada, porque sus umbrales son
cuantitativos y los teoremas solo dan constantes no especificadas.

**Detener y revisar** si aparece un valor certificado que contradiga una cota `[DEM]`.
