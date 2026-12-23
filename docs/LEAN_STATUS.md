# LEAN_STATUS — qué está verificado en Lean y qué descansa en papel

Estado al cierre de la Fase 5: a lo hecho en la Fase 3 se añaden las cotas inferiores del problema sin brecha. Biblioteca `HerglotzOR` en `lean/`, sin `sorry`, sin axiomas propios, sin `native_decide`.

## 1. Entorno y comprobación

| | |
|---|---|
| Lean | `leanprover/lean4:v4.20.0` (commit `77cfc4d1a4f6`) |
| Mathlib | `v4.20.0` (`c211948581bde9846a99e32d97a03f0d5307c31e`); mismas revisiones de dependencias que `BO_Big` |
| Construir | `cd lean && lake exe cache get && lake build` |
| Verificar | `cd lean && CLEAN=1 ./verify.sh`: recompila la biblioteca, busca `sorry`/`axiom`/`native_decide`, exige cero avisos y compara los axiomas de cada enunciado. Recompilación completa el 2026-12-23: 3 min 20 s con 4 núcleos. Deja en `lean/VERIFIED.json` la huella de las fuentes verificadas |
| Resultado | `Build completed successfully.` · `OK: 31 theorems, axioms propext, Classical.choice, Quot.sound` |
| Relación con `RheoOED` | Escrita de nuevo. Ninguna línea de más de 45 caracteres coincide con las de `BO_Big` (comparación automática). `BO_Big` no tiene licencia y no se ha copiado nada |

## 2. Salida exacta de `#print axioms` (`HerglotzOR/Axioms.lean`)

```text
info: HerglotzOR/Axioms.lean:14:0: 'HerglotzOR.affineRule_error' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:15:0: 'HerglotzOR.half_gap_le_of_errorAtMost' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:16:0: 'HerglotzOR.exists_optimal_affineRule' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:17:0: 'HerglotzOR.minimaxError_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:19:0: 'HerglotzOR.Certificate.ambiguity_le' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:20:0: 'HerglotzOR.Certificate.ambiguity_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:21:0: 'HerglotzOR.example_ambiguity' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:23:0: 'HerglotzOR.partial_fractions' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:24:0: 'HerglotzOR.exists_blaschke_rule' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:25:0: 'HerglotzOR.ambiguity_le_blaschke' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:26:0: 'HerglotzOR.exists_blaschke_estimator' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:28:0: 'HerglotzOR.exists_rational_rule' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:29:0: 'HerglotzOR.exists_gapped_rule' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:30:0: 'HerglotzOR.ambiguity_le_gapped' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:32:0: 'HerglotzOR.tendsto_blaschkeAbs' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:33:0: 'HerglotzOR.sum_residueWeight_le' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:34:0: 'HerglotzOR.ambiguity_le_lattice' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:35:0: 'HerglotzOR.eventually_ambiguity_le' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:37:0: 'HerglotzOR.exists_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:38:0: 'HerglotzOR.ambiguity_noiseless_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:39:0: 'HerglotzOR.minimaxError_noiseless_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:40:0: 'HerglotzOR.le_ambiguity_lattice' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:41:0: 'HerglotzOR.eventually_le_ambiguity' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:42:0: 'HerglotzOR.exists_le_ambiguity_of_card' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:44:0: 'HerglotzOR.matrixGaps_eq' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:45:0: 'HerglotzOR.scalar_collapse' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:46:0: 'HerglotzOR.rotatedAmbiguity_le' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:47:0: 'HerglotzOR.max_le_rotatedAmbiguity' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:48:0: 'HerglotzOR.not_commute' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:49:0: 'HerglotzOR.witness_rotated' depends on axioms: [propext, Classical.choice, Quot.sound]
info: HerglotzOR/Axioms.lean:50:0: 'HerglotzOR.witness_aligned' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Son los tres axiomas estándar de la lógica clásica de Lean/Mathlib.

## 3. Definiciones que conviene leer antes de fiarse de los enunciados

Lean garantiza las demostraciones, no que los enunciados digan lo que uno cree. Estas son las definiciones de las que depende todo:

| Definición | Significado | Comentario |
|---|---|---|
| `IsSpectrum S μ` | `μ` es probabilidad de Borel en `ℝ` y `μ Sᶜ = 0` | `S` es un conjunto cualquiera; no se pide compacto, ni cerrado, ni medible |
| `cauchy μ z` | $\int\frac{d\mu(r)}{z-r}$ | integral de Bochner; todos los nodos cumplen `0 < z.im`, así que es integrable |
| `ambiguity S F z ε` | $\sup\{\int Fd\mu_1-\int Fd\mu_2\}$ con $|G_{\mu_1}-G_{\mu_2}|\le2\varepsilon$ en los nodos | `sSup` real; todos los usos tienen `F` acotada y `S` no vacío, así que es un supremo genuino |
| `minimaxError S F z ε` | ínfimo del error en el peor caso sobre **todas** las funciones `T : (ι → ℂ) → ℝ` | sin hipótesis de medibilidad sobre `T` |
| `node β κ k` | $i\omega_k$, $\omega_k=\frac{2\pi}\beta(k+\kappa)$ | familia infinita, `k : ℕ` |
| `lineMeasure w g` | imagen en `ℝ`, por $b^{-1}$, de la medida de densidad $\frac{1}{2\pi}g$ en la circunferencia | solo aparece dentro de las pruebas; los enunciados finales hablan de `ambiguity` |
| `poisson w`, `atom r₀` | densidad suavizada en $w=E+i\eta$; masa en $r_0$ | los dos objetivos del trabajo |
| `IsMatrixSpectrum S ν M` | $d\Sigma=M\,d\nu$, $\nu$ probabilidad en $S$, $M\succeq0$ integrable, $\int M\,d\nu=I$ | toda $\Sigma\succeq0$ con $\Sigma(S)=I_d$ es de esta forma con $\nu=\operatorname{tr}\Sigma/d$ (Radon–Nikodym). **Esa equivalencia no está formalizada** |
| norma matricial | norma de operador (`Matrix.L2OpNorm`) | las otras normas de Schatten del Lema 0.4 quedan en papel |

`tests/test_lean_statements.py` transcribe a Python las definiciones y formas cerradas de los módulos (ejemplo de ruido pequeño, testigo, regla con brecha, rejilla) y las compara con cálculos independientes: 11 pruebas. `tests/test_phase5.py` hace lo mismo con los módulos de la Fase 5.

## 4. Inventario: Lean frente a papel

| `docs/THEORY.md` | En Lean | Teorema Lean | Solo en papel |
|---|---|---|---|
| Lema 0.1, dualidad | **Sí**, para $\varepsilon>0$, un número finito de nodos en $\mathbb C_+$, `F` medible y acotada, `S` no vacío. Es más general que el papel: no usa compacidad, y la regla óptima **existe** | `exists_optimal_affineRule`, `minimaxError_eq` | $\varepsilon=0$; nodos en $\mathbb R\setminus S$ |
| Lema 0.4, colapso escalar | **Sí**: los dos conjuntos de valores posibles son iguales, no solo sus supremos | `matrixGaps_eq`, `scalar_collapse` | normas de Schatten $p<\infty$; paso a densidades |
| Prop. 0.5 y 0.6 | No | — | todo |
| Lema 0.7, ruido pequeño hasta $\varepsilon^*$ | **Sí**, y un ejemplo cerrado con $\varepsilon^*=\frac14$ | `Certificate.ambiguity_eq`, `Certificate.ambiguity_le`, `example_ambiguity` | que exista certificado en cada problema concreto: es una hipótesis |
| Lema 1.1 | **Sí** (nodos infinitos permitidos) | `affineRule_error`, `half_gap_le_of_errorAtMost` | — |
| Lema 1.2, regla explícita | **Sí** | `exists_blaschke_rule`, `partial_fractions` | — |
| Lema 1.3, par extremal | **Sí**, en la forma 1.8.1 y para `B` continua hasta el borde del disco | `exists_pair` | `B` interior general |
| Teorema 1A, valor exacto sin ruido | **Sí**, igualdad, para nodos distintos entre sí y distintos de $z_*$ | `ambiguity_noiseless_eq`, `minimaxError_noiseless_eq` | — |
| Teorema 1B(a) | **Sí**, para cualquier selección finita de nodos | `ambiguity_le_blaschke`, `exists_blaschke_estimator` | — |
| Teorema 1B(b) | **Sí**, para todo $\varepsilon>0$ y todo $N$ | `le_ambiguity_lattice` | — |
| Lema 1.4 | **Sí**: $N^pq_N\to C_*$ y $R_N\le K\frac{2\pi}\beta N^2(N+1)(1+\sqrt2)^{2N-1}$ | `tendsto_blaschkeAbs`, `sum_residueWeight_le` | — |
| Teorema 1C | **Sí, las dos mitades**: para todo $c>C_*(\log(3+2\sqrt2))^p$ y todo $c'<C_*(2/e)^p$, $c'L^{-p}\le\pi\eta\Delta_\varepsilon\le cL^{-p}$ si $\varepsilon$ es pequeño | `eventually_ambiguity_le`, `eventually_le_ambiguity`, `ambiguity_le_lattice` | — |
| Teorema 1E, recuento | **Paso clave**: $\Delta_\varepsilon(W;\mathbb R)\ge c\,\lvert W\rvert^{-p}$ para todo $W\subset\Omega_\beta$ finito no vacío | `exists_le_ambiguity_of_card` | la cota superior y el enunciado para todo $M>1$ |
| Teoremas 1D y 1F, y los añadidos 1.8.2–1.8.5 | No | — | todo, incluida la constante exacta $C_*(\pi/2)^p$ |
| Teorema 2 | No | — | todo (uniformización, funciones de Green, periodos) |
| Proposición 3.7, cualquier número de bandas fuera de una brecha | **Sí** | `exists_gapped_rule`, `ambiguity_le_gapped`, `exists_rational_rule` | — |
| Teorema 3 | No. La Prop. 3.7 da la forma no asintótica de la regla de (C) | — | asintótica de (C) superior, cotas inferiores, (A) y (B) |
| Prop. 4.1, ángulo entre proyecciones | **Las dos cotas para $\vartheta>0$** | `rotatedAmbiguity_le`, `max_le_rotatedAmbiguity`, `sine_sq` | el caso $\vartheta=0$ y los exponentes (dependen del Teorema 2) |
| Testigo $2\times2$ (§4) | **Sí**: $0$ con el par que no conmuta, $\frac1{15}$ con $P_1=P_2$ | `not_commute`, `witness_rotated`, `witness_aligned` | — |
| Prop. 4.2 | No | — | todo |

**Resumen honesto.** En Lean están la dualidad, todas las reglas explícitas, las cotas no asintóticas *superior e inferior* del problema sin brecha, el valor exacto sin ruido, las dos mitades de la ley logarítmica (el orden $L^{-p}$, no la constante exacta) y la parte matricial finita. Descansan en las
demostraciones en papel de `docs/THEORY.md` y del manuscrito, pendientes de lectura humana: la constante exacta de 1F, sus extensiones (pesos, banda finita, ruido aleatorio), el Teorema 2 y el Teorema 3. El manuscrito no puede decir que sus teoremas principales estén «verificados formalmente» sin ese
matiz, y `paper/quality_gate.py` lo comprueba.

## 5. Módulos

| Módulo | Contenido |
|---|---|
| `Basic` | modelo, integrabilidad, monotonía, masas puntuales |
| `Duality` | error de una regla afín, cota del punto medio, separación en dimensión finita, minimax $=\Delta/2$ |
| `Discrete` | espectros finitos; un certificado con signo da una cota inferior |
| `SmallNoise`, `Example` | ley afín hasta $\varepsilon^*$ y su ejemplo |
| `PartialFractions` | fracciones simples por interpolación de Lagrange |
| `Blaschke` | regla explícita para la densidad suavizada |
| `Multiband` | regla de una función racional; $B+1/B$ con brecha, sin funciones elípticas |
| `Matsubara` | $C_*$, crecimiento $(1+\sqrt2)^{2N}$, ley logarítmica superior |
| `Extremal` | coordenada de la circunferencia, fórmulas de Cauchy y de la media, medidas en `ℝ` con densidad dada en la circunferencia |
| `ExtremalPair` | par extremal para una función analítica del disco de módulo $\le1$ |
| `LowerBound` | valor exacto sin ruido; factor de amortiguación $\exp\frac{i\tau z}{1-i\delta z}$; cota inferior con ruido en la rejilla |
| `LogLaw` | mitad inferior de la ley logarítmica; cota inferior por número de nodos |
| `Collapse`, `Rotated` | medidas matriciales, ángulo, testigo |
| `Axioms` | `#print axioms` |

## 6. Ampliaciones posibles, por orden de valor

1. La constante exacta de 1F: falta comparar de modo uniforme sumas sobre la rejilla con integrales (Lema 1.6). Es largo, pero no necesita teoría que falte en Mathlib.
2. $\varepsilon=0$ en la dualidad para un número arbitrario de nodos, por paso al límite.
3. El caso $\vartheta=0$ de la Proposición 4.1.
4. Los Teoremas 2 y 3 necesitan funciones de Green, medida armónica y periodos en dominios múltiplemente conexos, que Mathlib v4.20.0 no trae; no se recomienda.
