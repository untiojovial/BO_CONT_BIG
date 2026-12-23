# REUSE AND OVERLAP — relación exacta con `BO_Big`

## 1. Upstream

| Campo | Valor |
|---|---|
| Repositorio | https://github.com/untiojovial/BO_Big (**solo lectura**, nunca modificado) |
| Commit | `89c74d7aec0e90a352f1a9ef3eb0f8ae6b04e30d` (2026-12-22, árbol `9b03873493261bb13957d9e42d872bcc621563fd`) |
| Herramientas | Lean `v4.20.0`, Mathlib `v4.20.0` (`c211948…`), paquete `RheoOED` |
| Copia local | fuera de este repositorio (p. ej. `/tmp/bo_big_ref`), excluida de git |
| Inventario | `upstream/BO_BIG_MANIFEST.json`: SHA-256 de los 123 archivos del árbol; 22 consultados; 0 reutilizados |
| Verificación | `python upstream/bo_big_manifest.py verify /tmp/bo_big_ref` |
| Licencia | **`BO_Big` no tiene archivo LICENSE.** Ningún código, texto o prueba Lean puede copiarse sin decisión expresa del titular (anotado en `paper/SUBMISSION_CHECKLIST.md`). |

## 2. Resultados que pertenecen a `BO_Big` (no se reivindican)

Numeración de `paper/main.tex` de `BO_Big` (contador común). Todos son `[CONOCIDO]` para este proyecto.

| `BO_Big` | Enunciado | Lean (`RheoOED`) | Papel en HERGLOTZ-OR |
|---|---|---|---|
| Teorema 1 | Dualidad; las reglas afines son óptimas | `affine_rule_optimal` (hasta un umbral de ruido) | El Lema 0.1 de `docs/THEORY.md` es su adaptación al núcleo de Cauchy; se cita |
| Teorema 2 | $\Delta_0(W)=\operatorname{sech}^2\sum_jh(\omega_j)$; caso sin calibrar con $\tfrac12h(\infty)$ | `closed_form` (calibrado) | Caso $m=1$, $N$ finito, vía el Lema 0.3 |
| Corolario 3 | $h$ decrece; $b=\infty$: $h(\omega)\sim\sqrt{2a/\omega}$; barridos logarítmicos | no formalizado | Usado en E-004 y E-007 |
| Teorema 4 | $\Delta_\varepsilon=\Delta_0+2\varepsilon\|g\|_1$ hasta $\varepsilon^*$ | `exact_ambiguity` | Modelo para el análogo con $N$ finito en el Pilar B |
| Lema 5, Teorema 6, Corolarios 7–8, Observación 9 | Patrón $\sin^2((j-1)\pi/2n)$, constantes $A,B$, pasos iguales, repeticiones | `optimal_pattern`, `pattern_shares`, `small_noise_*`, `equal_gaps`, `random_*` | **Fuera del alcance**: diseño 1D en una banda |
| Teorema 10, Corolario 11 | Ley universal; por qué Chebyshev | `universal_value`, `universal_design` | Fuera del alcance (se cita si procede) |
| Teorema 12 | Tiempos óptimos en relajación | `prediction`, `permanent_part` | Fuera del alcance |
| Teorema 13 | Límite $c\varepsilon^\gamma\le\Delta_\varepsilon(\Omega)\le C\varepsilon^\gamma$ en el rayo; $\lceil M\log(1/\varepsilon)\rceil$ frecuencias; nodos necesarios; $\gamma_\infty$ | `fundamental_limit`, `frequencies_needed`, `limit_exponent` | Caso $m=1$ de A1–A2. En la normalización de Cauchy solo se transfiere la cota inferior (Lema 0.3, E-006) |
| Teorema 14 | Extrapolación de Richardson (Huber; Huang–Studden) | `tilted_chebyshev_optimal` | Fuera del alcance |
| §8.3, ec. (curve) | Curva de diferencia del par extremal | no formalizado | Usada de forma heurística en H-B1 |
| §7, observación final | «$\gamma$ es la medida armónica de la banda vista desde 0» | — | **Solo una observación en `BO_Big`**, no un teorema; su prueba en el contexto multibanda corresponde a A1 |

## 3. Diccionario de convenciones (Lema 0.3 de `docs/THEORY.md`, `[DEM]`)

| | `BO_Big` | HERGLOTZ-OR |
|---|---|---|
| Espectro | tasas $r\in S=\{0\}\cup[a,b]$, $\mu\in\mathcal P(S)$ | el mismo $S$ (en general $S=\{r_0\}\cup S_{\rm bg}$) |
| Lectura | $R_\mu(\omega)=G'+iG''=\int\frac{i\omega}{i\omega+r}d\mu$ | $G_\mu(z)=\int\frac{d\mu(r)}{z-r}$, $z\in\Omega$ |
| Relación | $R_\mu(\omega)=\overline{i\omega\,G_\mu(i\omega)}$ | |
| Ruido | $\le\varepsilon$ en $G'$ y en $G''$ por separado | $\le\varepsilon$ en $\lvert G(z)\rvert$ |
| Objetivo | $\theta=\mu(\{0\})$ | $\int F\,d\mu$, p. ej. $\mu(\{r_0\})$ o $A_\eta(E_0)$ |
| Normalización | caso calibrado $\mu(S)=1$ (y un caso sin calibrar) | $\mu(S)=1$; matricial $\Sigma(S)=I_d$ |

Comparación cuantitativa: $\Delta^{\rm BO}_{\varepsilon\omega_{\min}/\sqrt2}\le\Delta^{\rm HOR}_\varepsilon\le\Delta^{\rm BO}_{\varepsilon\omega_{\max}}$ para diseños en $[\omega_{\min},\omega_{\max}]$.
Sin ruido coinciden exactamente.

## 4. Separación matemática exacta del nuevo manuscrito

El manuscrito nuevo **solo** podrá reivindicar lo que caiga fuera de §2. Ejes de separación respecto de `BO_Big`:

1. **Espectro:** $m\ge2$ bandas y $S_{\rm bg}$ compacto general (en `BO_Big`, un único intervalo).
2. **Geometría de los datos:** condensadores múltiplemente conexos con $\Omega$ compacto arbitrario, y sobre todo **rejillas
   discretas infinitas de Matsubara** (en `BO_Big`, diseños finitos en una banda o el rayo continuo completo).
3. **Modelo de ruido:** normalización de Cauchy con error en módulo. Equivalente a `BO_Big` en bandas acotadas salvo
   constantes (Lema 0.3); distinto cuando $\infty\in\Omega$ y en las rejillas de Matsubara.
4. **Objetivos:** densidades suavizadas $A_\eta(E_0)$ y residuos en brechas internas (en `BO_Big`, $\theta$ y $G(T)$).
5. **Medidas matriciales:** ausentes en `BO_Big`. Tras los Lemas 0.4–0.6 solo C2.2 aporta algo genuinamente matricial.
6. **Lean:** biblioteca nueva `HerglotzOR`, independiente de `RheoOED`.

Requisito de coherencia (Fase 2, punto 2): toda especialización a $m=1$ debe reproducir los Teoremas 2 y 13 de
`BO_Big`, y se presentará como **comprobación**, citando `BO_Big`, nunca como resultado nuevo.

**No son contribuciones del manuscrito nuevo:** todo lo listado en §2; el patrón $\sin^2$, la universalidad y el reparto de
repeticiones; la interpretación reológica y los datos reales de `BO_Big`.

## 5. Reutilización de material

| Tipo | Estado | Regla |
|---|---|---|
| Texto del manuscrito | nada reutilizado | prohibido copiar; se cita |
| Código Python (`src/rheo_oed`) | nada reutilizado | sin licencia: solo con autorización del titular; si se reutiliza, `reused: true` y destino en el manifiesto |
| Pruebas Lean (`lean/RheoOED`) | nada reutilizado | ídem. La **idea** de sustituir funciones de Jacobi por pasos de Landen puede adoptarse citando `BO_Big`. Fase 3: `HerglotzOR` está escrita de nuevo; una comparación automática no encuentra ninguna línea de más de 45 caracteres en común. `ambiguity_eq` (Lema 0.7) y la dualidad adaptan **enunciados** de `BO_Big` (Teoremas 4 y 1) y se atribuyen |
| Datos experimentales | nada reutilizado | fuera del alcance |

## 6. Riesgos editoriales de solapamiento

* `BO_Big` no está publicado (preparado para *Inverse Problems*). El manuscrito nuevo debe citarlo como preprint público
  con identificador estable, y declarar al editor el manuscrito relacionado.
* El caso $m=1$ de los Pilares A y B ya está, total o parcialmente, en `BO_Big`. Debe presentarse como tal en el
  texto, en la tabla de teoremas y en el apéndice Lean.
