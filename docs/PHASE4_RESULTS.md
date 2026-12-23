# FASE 4 — Resultados

## Enmiendas al protocolo

### Enmienda 1 (2026-12-23, después de la primera corrida final)
* **Qué pasó.** La primera corrida produjo 49 de 50 resultados (commit `7f6bd84`). Falló `bench3_matrix.py final angles 2` ($\vartheta=0{,}05$) con un `IndexError` en `recovery.py`.
* **Causa.** Con $\varepsilon=10^{-2}$, separar los canales a partir de las dos diagonales amplifica el ruido por encima del umbral en que los datos dejan de informar. Ahí $\Delta=1$, ningún nodo está activo, y el solver se quedaba con una lista vacía.
* **Cambio.** Una línea de `src/herglotzor/recovery.py`: si no hay nodos activos, se conservan los que había. **No cambia ningún parámetro, método, métrica ni criterio.**
* **Qué se había visto.** Los registros de los otros 49 trabajos. No se había generado el resumen ni ningún veredicto.
* **Qué se hace.** Nueva congelación (`FREEZE.json`; la original queda en `FREEZE_1.json`) y repetición de la corrida **completa**, comparada con la primera.

### Precisión sobre el texto del protocolo
La tabla de §4 cita la Proposición 0.5 para decir que la regla minimax no necesita la positividad. En el caso escalar la referencia directa es el Lema 0.1: la clase ya es la de medidas de probabilidad, y las reglas afines alcanzan el error minimax entre **todos** los estimadores.

## 1. Veredicto

**Fase 4 cerrada.** Las tablas completas están en [`results/phase4/SUMMARY.md`](../results/phase4/SUMMARY.md), generadas desde los JSON; los veredictos, en `results/phase4/criteria.json`, los calcula código congelado.

| Criterio | Resultado |
|---|---|
| B1.1 certificados · B1.2 pendientes · B1.5 cobertura | cumplidos en los dos casos |
| B1.3 diseño de equilibrio a factor $\le2$ | cumplido: 1,960 (`half_filled`) y 1,759 (`doped`). **Con reserva**, véase §2 |
| **B1.4** regla explícita a factor $\le6$ | `half_filled` cumplido (5,450); **`doped` NO cumplido (6,464)** |
| B2.1 cobertura · B2.2 par menos favorable · B2.3 frente a Backus–Gilbert | cumplidos en los tres espectros |
| B2.4 error medio | sin umbral; la regla minimax **no** gana en ningún caso |
| B3.1–B3.5 | cumplidos en los tres ángulos |
| B4.1 | cumplido: 55 filas, mínimo 43 cifras |

Ningún valor certificado contradice una cota `[DEM]`.

## 2. Lo que enseñan los datos

### Banco 1 — pico de Kondo entre bandas de Hubbard
* **La ley $\varepsilon^\gamma$ se ve desde $\varepsilon=10^{-2}$.** Pendiente 0,7121 frente a $\gamma=0{,}7118$ (`half_filled`) y 0,7248 frente a 0,7245 (`doped`); $\log(\Delta/\varepsilon^\gamma)$ se mueve menos de 0,04 en diez décadas.
* **Entre 4 y 14 frecuencias hacen el trabajo de 200.** El diseño de equilibrio pierde como mucho un factor 1,96. Con el mismo número de frecuencias equiespaciadas la pérdida llega a 1190.
* **La malla geométrica es un rival serio.** Con el mismo $n$ gana al diseño de equilibrio hasta $\varepsilon=10^{-7}$ (`half_filled`) y $10^{-8}$ (`doped`), y pierde después (2,79 frente a 1,96 en $10^{-12}$). La ventaja del diseño de equilibrio es asintótica.
* **B1.3 se cumple por poco, y no es «factor 2 siempre».** El cociente sube cuando baja el margen $n-L/2V$, que en `half_filled` va de 1,91 a 1,43. Cálculo exploratorio **fuera del protocolo**: el cociente es 1,994 en $10^{-13}$, **2,022 en $10^{-14}$** y 2,043 en $10^{-15}$; en $10^{-14}$, con un nodo menos sale 4,02 y con uno más 1,47 (`results/phase4_extra/`).
  El Teorema 2 garantiza una constante, no que valga 2. El manuscrito debe decirlo así.
* **B1.4 no se cumple en `doped`:** la regla explícita llega a un factor 6,46 en $10^{-5}$ (umbral 6). No contradice el Teorema 2, que no fija la constante. El umbral, elegido con el piloto, era optimista.

### Banco 2 — rejilla de Matsubara
* **Las garantías se cumplen.** Los dos intervalos certificados contienen el valor verdadero en las 30 600 pruebas, y ningún método baja de $\Delta/2$ en el par menos favorable.
* **La regla minimax no es la mejor con ruido aleatorio.** Nunca es la mejor de los siete métodos: su error medio es entre 1,01 y 7,0 veces el del mejor. Backus–Gilbert con $\lambda$ ajustado a su propia cota es el mejor en 7 de 9 casos y queda a menos del 17 % en los otros dos, donde gana `pick`. Es lo que se registró de antemano: está optimizada para el peor espectro compatible, no para estos.
* **Lo que se gana es la garantía.** La mejor cota de peor caso de Backus–Gilbert es entre 1,31 y 2,00 veces mayor que la minimax. Y Backus–Gilbert ajustado a su propia cota sale muy bien parado en error medio: para uso práctico es una alternativa razonable, y eso hay que decirlo.
* **El problema es difícil para todos.** Con $\varepsilon=10^{-6}$ la semianchura certificada media sigue siendo 0,098 en `bw` (valor medio de la densidad: 0,137), 0,143 en `hubbard` (0,124) y 0,90 en `qcd` (0,64). Bajar el ruido cuatro órdenes de magnitud solo la reduce entre 1,8 y 2,6 veces.
  Sin información adicional sobre el espectro, **ningún** método puede garantizar más. Va en la línea de la mejora solo logarítmica que da el Teorema 1.
* **El disco de Weyl sin ruido no es una barra de error.** Aplicado a datos ruidosos, deja fuera el valor verdadero entre el 4 % y el 20 % de las veces.
* **Conocer el soporte importa poco en `bw` y bastante en `hubbard` y `qcd`** con $\varepsilon$ pequeño (semianchura 0,143 frente a 0,180 en `hubbard`, $10^{-6}$).

### Banco 3 — dos orbitales con bandas rotadas
* **El salto de exponente se resuelve por fin.** La Fase 1 no podía separarlo. Aquí las pendientes quedan claramente separadas:

  | $\vartheta$ | `full` | `diagonal` | `channel` | `channel`/`full` en $10^{-12}$ |
  |---|---|---|---|---|
  | $\pi/2$ | 0,7505 | 0,7502 | 0,5565 | 254 |
  | 0,3 | 0,7511 | 0,7553 | 0,5597 | 97,5 |
  | 0,05 | 0,7592 | 0,7488 | 0,5586 | 24,7 |
  | teoría | 0,7383 | 0,7383 | 0,5602 | |

  Las dos primeras columnas quedan algo por encima de la teoría (hasta 0,021): a la suma contribuye todavía la banda $S_2$, con exponente 0,775, y las constantes oscilan.
* **Con ángulo pequeño la garantía tarda en compensar.** Para $\vartheta=0{,}05$ la cota `full` solo mejora a `channel` desde $10^{-5}$. Es la cota, no la verdad: en $10^{-4}$ el programa cónico da 0,50 veces la cota para $\vartheta=0{,}3$ y 0,39 veces para $\vartheta=0{,}05$,
  y queda por debajo de `channel` en los nueve casos comparables ($\varepsilon=10^{-2},10^{-3},10^{-4}$) `[NUM]`. La cota superior de la Proposición 4.1 no es ajustada para ángulos pequeños.
* **La ganancia viene de conocer las proyecciones, no de medir los elementos no diagonales.** Con las dos diagonales juntas y las $P_i$ conocidas se obtiene el mismo exponente, y una cota entre 1,04 y 2,03 veces mayor. Medir la matriz completa mejora la constante. Hay una excepción: si $\sin(2\varphi+\vartheta)=0$ (bandas giradas simétricamente respecto de los orbitales) las diagonales solo ven $\mu_1+\mu_2$ y los elementos no diagonales sí son necesarios. El manuscrito debe decirlo así.
* **Con $\vartheta=\pi/2$ la cota superior es exacta:** el programa cónico da el mismo valor salvo un 0,2 %.
* **$G_{12}$ solo en la semiventana superior** es claramente peor: en $10^{-4}$, 0,136 frente a 0,0187 con la matriz completa.

### Banco 4 — tabla de verificación
* 55 comparaciones; la peor coincide en 43 cifras. Las 12 brechas primal–dual (seis problemas, $\varepsilon=10^{-4}$ y $10^{-8}$) están certificadas `[ARB]` con anchura relativa entre $10^{-45}$ y $10^{-44}$.
* Cuatro filas ($\gamma$ y $V$ de `doped` y `rotated_union`) comparan dos resoluciones del **mismo** método, porque no hay forma cerrada: valen menos que las demás.

## 3. Reproducibilidad
* Dos corridas completas (antes y después de la enmienda 1): los 49 registros comunes coinciden en **todas** las cifras. La corrida final tarda 18 minutos con 4 núcleos.
* `experiments/phase4/run.sh final` repite todo; `tests/test_phase4.py` comprueba que los registros llevan el SHA-256 del protocolo y que nada congelado ha cambiado.

## 4. Limitaciones
* **Ruido acotado e independiente entre frecuencias.** Sin ruido gaussiano ni correlacionado, que es lo habitual en Monte Carlo cuántico y en QCD en retículo.
* **Espectros sintéticos.** No se resuelve ningún modelo microscópico. El pico de Kondo es una masa puntual en posición conocida, y los datos de `qcd` son de Matsubara, no correladores euclídeos.
* **Rivales mínimos.** Implementaciones propias de cada idea, no los programas publicados. Sin MaxEnt, métodos bayesianos ni aprendizaje automático. Nada de aquí permite decir que se supera a un programa concreto.
* **Tres espectros y una temperatura cada uno.** El orden por error medio puede cambiar con otros.
* **Umbrales** elegidos por el autor del código después de ver pilotos con otros parámetros.
* **Banco 3:** proyecciones de rango uno conocidas exactamente; control cónico solo hasta $10^{-4}$, en malla y doble precisión.
