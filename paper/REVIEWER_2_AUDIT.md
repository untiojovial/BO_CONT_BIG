# Auditoría adversarial #2: informe simulado de Reviewer #2

**Qué es esto.** Un informe hostil sobre `paper/main.tex`, escrito para encontrar motivos reales de rechazo. **Lo ha hecho el mismo agente que escribió el manuscrito: no es una revisión independiente** y no sustituye la lectura de una persona experta. La primera ronda, sobre las demostraciones, está en `docs/ADVERSARIAL_MATH_AUDIT.md`.

Estados: `CORREGIDO` (cambiado en texto, código o Lean) · `DECLARADO` (cierto, y el manuscrito lo dice) · `RECHAZADO` (infundado, con la razón) · `AUTOR` (decisión humana, apuntada en `paper/SUBMISSION_CHECKLIST.md`). La puerta de calidad no deja publicar con una fila en otro estado.

## 1. Informe

> **Recomendación: *major revision*, cerca del rechazo.**
> El trabajo fija el error óptimo al inferir una medida espectral a partir de datos ruidosos en frecuencias de Matsubara. El resultado principal, el límite exacto del Teorema 1.1(a), me parece correcto e interesante. Tengo estas reservas:
> 1. Que la continuación analítica es inestable con pérdida logarítmica o potencial se sabe desde hace medio siglo. Los autores deben decir con exactitud qué es nuevo.
> 2. El modelo de ruido, determinista y uniforme, no es el de los datos de Monte Carlo.
> 3. El espectro no acotado del Teorema 1.1(a) no es el de ningún retículo.
> 4. El apéndice de Lean verifica lo fácil (las cotas superiores) y deja fuera las cotas inferiores, que son lo que da valor al artículo.
> 5. Los Teoremas 1.2 y 1.3 tienen constantes sin especificar que degeneran.
> 6. Los experimentos muestran que el método propuesto pierde en promedio frente a todos los demás.
> 7. El título promete recuperación «no conmutativa», y la parte matricial son proposiciones cortas.
> 8. Las demostraciones las ha escrito una herramienta de IA. ¿Quién responde de ellas?

## 2. Hallazgos

| Nº | Hallazgo | Gravedad | Qué se ha hecho | Estado |
|---|---|---|---|---|
| R2-01 | Las cotas inferiores no estaban en Lean; el apéndice cubría solo la mitad fácil. | alta | Módulos `Extremal`, `ExtremalPair`, `LowerBound` y `LogLaw`: par extremal, valor exacto sin ruido, cota inferior con ruido para todo $\varepsilon$ y $N$, mitad inferior de la ley logarítmica y paso clave del recuento. De 25 a 31 teoremas. | CORREGIDO |
| R2-02 | La constante exacta, el Teorema 1.2 y el 1.3 siguen sin formalizar. | media | Se dice en el resumen, en la introducción, en las limitaciones y en el apéndice B. La puerta impide escribir «formally verified» sin decir qué. | DECLARADO |
| R2-03 | Solo hay ruido acotado; los datos reales tienen error estadístico. | alta | Teorema 1.1(f), nuevo: con ruido aleatorio la regla conserva el límite exacto, y con ruido gaussiano independiente ningún estimador lo mejora, ni en la constante. Observación análoga para la ventana, con un hueco $L^{\gamma/2}$ que se declara. Ruido correlacionado: solo la cota superior. | CORREGIDO |
| R2-04 | El espectro ilimitado no es físico. | alta | Teorema 1.1(c), nuevo: la ley $L^{-p}$ sigue valiendo para $[-R,R]$ si $R\ge c_0\log\frac1\varepsilon$. Se dice que falla con $R$ fijo y que no se sabe si sobrevive la constante exacta. | CORREGIDO |
| R2-05 | La introducción decía que el resultado «no depende de si el error es absoluto o relativo». Es falso para pesos generales. | alta | Teorema 1.1(b) con la hipótesis exacta (pesos entre dos potencias), y la frase se limita a eso. | CORREGIDO |
| R2-06 | Novedad frente a Grabovsky–Hovsepyan, Miller y el teorema de las dos constantes: el exponente $\gamma$ no es nuevo. | alta | §1.3 lo dice expresamente y acota lo que se reclama: orden exacto para una masa puntual fuera de varias bandas, regla racional explícita y recuento $\frac L{2V}+O(1)$ para todo diseño. Añadidos Miller (1970) y Bertero–Boccacci–Pike (1982). | CORREGIDO |
| R2-07 | Novedad frente a Widom y Pell–Abel: con varias bandas la función extremal es multivaluada. | media | §1.3 y §4: se permite una constante distinta por banda, lo que evita las condiciones de periodo y solo cuesta un factor acotado. Se dice que la asintótica de Widom es más fina. | DECLARADO |
| R2-08 | El «causal bootstrap» y Lehner ya calculan intervalos óptimos por dualidad. | alta | §1.3 los reconoce como los más próximos, dice qué contienen y qué no se ha encontrado en ellos: la dependencia con el ruido, con $\beta$ y $\eta$, y con el número de frecuencias. | DECLARADO |
| R2-09 | Las leyes logarítmicas con constante exacta existen en deconvolución (Fan; Butucea–Tsybakov; Cavalier et al.). No se citaban, y tras añadir el ruido aleatorio la omisión era grave. | alta | Párrafo «Statistical inverse problems»: el mecanismo es el mismo; cambian la clase, el diseño discreto fijo y el origen del exponente y la constante. | CORREGIDO |
| R2-10 | Donoho ya prueba que las reglas afines son casi minimax con ruido gaussiano. | media | Citado, con la diferencia: aquí la pérdida tiende a cero. Comprobado contra su resumen («within a few percent of minimax»). | CORREGIDO |
| R2-11 | El equilibrio con restricción es de Rakhmanov, Dragnev–Saff, Beckermann–Kuijlaars y Beckermann–Gryson. | media | §1.3 lo atribuye. Lo propio es la solución explícita en una rejilla infinita con error $O(\log L)$ en el potencial. | DECLARADO |
| R2-12 | El Teorema 3.3 (sin ruido) es Nevanlinna–Pick en el peor caso. | media | Se dice que puede ser folclore y no se reclama. | DECLARADO |
| R2-13 | «No se ha encontrado» en arXiv y OpenAlex no es «no existe». | media | §1.3 lo dice y añade que no se consultaron MathSciNet ni zbMATH. | AUTOR |
| R2-14 | Las constantes de los Teoremas 1.2 y 1.3 no son explícitas y degeneran cuando se cierra un hueco. | media | Limitación (c). Solo las cotas del Teorema 3.4 y de la Proposición 5.2 son explícitas. | DECLARADO |
| R2-15 | Casos degenerados: $z_*$ en la rejilla; ínfimo de $\eta$ que quizá no se alcanza. | media | Se dice qué pasa si $z_*=i\omega_m$ ($C_*=0$ y $\Delta_\varepsilon\le2\varepsilon/\pi$). La parte (e) habla de ínfimo y fija $E_0$. | CORREGIDO |
| R2-16 | Bosones: la medida espectral no es positiva y los pesos no se explicaban. | media | Se pasa a $A(\omega)\,d\omega/\omega$, con peso $1/\omega_k$ en el ruido, cubierto por (b). | CORREGIDO |
| R2-17 | «Ninguna elección de $n$ frecuencias mejora a las $n$ primeras», en el espectro acotado, no llevaba condición sobre el ruido. | media | Enunciada con su condición, $2n\log n+C''n\le L$. | CORREGIDO |
| R2-18 | «Si la clase es invariante por conjugación unitaria, las reglas no lineales no ganan»: la prueba solo cubre una clase concreta. | media | La frase habla ahora de la clase de todas las medidas matriciales positivas de masa total $I$. | CORREGIDO |
| R2-19 | En el paso 3 de la prueba del límite, $C$ y $C_2$ podían parecer circulares. | baja | Se dice que $C$ no depende de $C_2$. | CORREGIDO |
| R2-20 | «Gaussianas complejas estándar» es ambiguo (varianza por componente o total), y faltaba la medibilidad del estimador. | baja | Enunciado con $\mathbb E\lvert\xi_k\rvert^2=1$, circulares, y estimadores medibles. | CORREGIDO |
| R2-21 | La masa total exacta es una hipótesis fuerte. | media | Limitación (a): con solo una cota de la masa, las cotas inferiores valen y las reglas habría que modificarlas; no se ha hecho. | DECLARADO |
| R2-22 | La regla minimax pierde en promedio con espectros suaves. | alta | El texto lo dice en los experimentos: nunca fue la mejor en error medio. Lo que aporta es la mejor garantía y la prueba de que no hay otra mejor. | DECLARADO |
| R2-23 | Los métodos rivales son implementaciones propias mínimas, con espectros sintéticos. | alta | Se dice; el texto no afirma superar a ningún programa publicado. Comparar con programas publicados y datos de Monte Carlo es decisión del autor. | AUTOR |
| R2-24 | La convergencia al límite es muy lenta. | media | El texto da el cociente en $\varepsilon=10^{-14}$ y remite al Teorema 3.4 para ruidos realistas. | DECLARADO |
| R2-25 | El título promete «non-commutative» y «capacity», pero la ganancia matricial viene de conocer las proyecciones. | media | El título viene de la especificación. Se propone una alternativa en la lista de envío. | AUTOR |
| R2-26 | El manuscrito compañero `BO_Big` no está publicado ni tiene licencia. | alta | §1.3 separa qué pertenece a cada trabajo. Publicarlo antes es tarea del autor. | AUTOR |
| R2-27 | El resumen decía que los datos «contienen toda la información» de unas pocas frecuencias. | media | Reescrito con el enunciado del teorema. | CORREGIDO |
| R2-28 | Una frase daba un intervalo con doble signo negativo. | baja | Corregido en las macros y en el texto. | CORREGIDO |
| R2-29 | Dos figuras y una tabla no se mencionaban en el texto, y había tres referencias sin citar. | baja | Mencionadas y citadas; la puerta lo comprueba. | CORREGIDO |
| R2-30 | El texto remitía a una lista de equipo, versiones y comandos que no existía. | media | Creado `docs/REPRODUCIBILITY.md`. | CORREGIDO |
| R2-31 | 52 de las 57 referencias solo se han comprobado por metadatos o resumen. | alta | Marcadas en `references.bib`. Hay que leerlas antes de enviar. | AUTOR |
| R2-32 | ¿Quién responde de unas demostraciones escritas con IA? | alta | Los autores. La declaración y la lectura de las pruebas que no están en Lean son previas al envío. | AUTOR |
| R2-33 | ¿Es circular comprobar las cotas con un solver propio? | media | No: cada valor certificado lleva una regla y un par dual evaluados en aritmética de bolas, sin depender del solver, y el Benchmark 4 repite los cálculos por otra vía. | RECHAZADO |
| R2-34 | ¿Es trivial la cota inferior gaussiana porque los datos son infinitos? | media | No: el par se anula en los nodos informativos y la suma de las distancias en el resto tiende a cero; promediar infinitas frecuencias no ayuda. Está en el paso 4 de la prueba. | RECHAZADO |

## 3. Qué se intentó refutar con números

- **Ruido aleatorio.** 12 casos, $L=20,\dots,600$ (`experiments/phase5/random_noise.py`): la ley queda siempre entre la cota inferior y la superior, y la superior baja hasta 1,06–1,08 veces la ley. No refutado.
- **Banda finita.** El par dual da $L^pD$ acotado inferiormente hasta $L=1000$ en tres configuraciones, incluida $c_0=0{,}3$ (`tests/test_phase5.py`). Los valores certificados con $R=c_0L$ siguen la misma ley. No refutado.
- **Definiciones de los módulos nuevos de Lean**, transcritas a Python y comparadas con cuadraturas independientes (`tests/test_phase5.py`).

Un cálculo que no refuta no demuestra. Las pruebas están en el manuscrito.

## 4. Lo que un referee puede seguir objetando

1. Los Teoremas 1.2 y 1.3 descansan solo en papel. Son los que más necesitan una lectura humana, sobre todo §4.3–§4.6 y §5.2–§5.4.
2. La constante exacta para la banda finita y para los datos correlacionados está abierta.
3. La parte matricial es breve. Si la revista pide un solo tema, es lo primero que se puede recortar.
4. La comparación numérica no sirve para vender un método, solo para ilustrar los teoremas.

**Dictamen.** No queda ningún hallazgo sin atender. Las seis filas `AUTOR` no las puede cerrar el agente, y el manuscrito **no está listo para enviarse** hasta que alguien las cierre.
