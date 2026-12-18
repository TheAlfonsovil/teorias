# ¿Puede insertarse cualquier núcleo de carga positiva?

Hay dos preguntas distintas: insertar varios protones separados y añadir un único núcleo móvil de carga $q$. En la segunda hay una sola coordenada nuclear y no existe repulsión interna entre $q$ protones puntuales. Por tanto, no se puede deducir esa cota sumando directamente cotas de protones.

## 1. Un solo núcleo: resultado demostrado para familias con suficiente carga de comparación

Se inserta un núcleo $y$ de carga entera $q\ge1$ y masa $m>0$, con $N$ electrones fijos y con carga nuclear final $N$ para neutralizar el precursor de carga $-q$. No se impone simetría nuclear. Se permiten núcleos del precursor más ligeros o de carga menor que $q$; la condición siguiente determina cuáles pueden usarse para comparar. Escribimos $S_q=E_--E_+$.

Para las etiquetas finales, incluido $y$, pongamos

$$
J_q=\{j:\ z_j\ge q,\ m_j/z_j\ge m/q\},\quad
W_q=\sum_{j\in J_q}z_j,\quad
k_q=\max_{\substack{j\in J_q\\z_j>q}}\left(1+\frac{z_j(m_j/m-1)_+}{z_j-q}\right),
$$

donde $a_+=\max\{a,0\}$ y el máximo vacío vale cero. Con las mismas constantes $B_{\rm el}$ y $F$ definidas en la [cota refinada](cota_refinada.md),

$$
0\le S_q\le \frac{qN}{W_q}B_{\rm el}F(k_q). \tag{3}
$$

En particular, si $W_q/N\ge f>0$, $B_{\rm el}$ y $k_q$ están uniformemente acotados en la familia y $q$ es fijo, se obtiene la cota $qB_{\rm el}F(k_q)/f$ independiente del tamaño. Cuando todo núcleo cumple el criterio de comparación, $W_q=N$. Para $q=1$, $m=m_p$, todos los núcleos de v5 cumplen el criterio y se recupera la cota refinada.

### Derivación y condición de masa

Con la notación de la cota refinada, $S_q\le -T_y-qU_y+\varepsilon$. Para $z_j=q$ en $J_q$ se borra el núcleo $j$ y se sustituye la masa del núcleo superviviente $y$ por $m_j\ge m$, o se borra directamente $y$ si $j=y$. En ambos casos $S_q\le d_j+\varepsilon$. Para $z_j>q$ y $j\in J_q$, el intercambio da

$$
\delta T=(m_j/m-1)T_j+(m/m_j-1)T_y,\qquad
\delta V=(z_j-q)\big[U_y-U_j-(z_j-q)I_{yj}\big].
$$

Usando $\delta T+\delta V\ge-\varepsilon$, se obtiene, con $b_j=z_j-q>0$,

$$
\frac{z_j}{q}S_q\le d_j+
\left(1+\frac{z_j(m_j/m-1)}{b_j}\right)T_j+
\frac{z_j}{q}\left(-1+\frac{q(m/m_j-1)}{b_j}\right)T_y
-z_j b_j I_{yj}
+\left(\frac{z_j}{q}+\frac{z_j}{b_j}\right)\varepsilon .
$$

El coeficiente de $T_y$ es no positivo exactamente cuando $m_j/z_j\ge m/q$. Por ello se puede descartar ese término y el de $I_{yj}$; la parte positiva de $m_j/m-1$ da un mayorante para el coeficiente de $T_j$. Al sumar solo sobre $J_q$, se reemplaza $\sum_{J_q}d_j$ por $\sum_jd_j+(L-|J_q|)\varepsilon$, ya que cada núcleo no usado cumple $d_j\ge-\varepsilon$. La ecuación (1) de la nota refinada acota la suma. Si $z_j>q$, entonces $b_j\ge1$ y el error de la comparación es a lo sumo $2z_j\varepsilon$; como $W_q\le N$ y $L\le N$, el error total después de la suma es a lo sumo $4N\varepsilon$. Aplicar la cota sobre $3T+k_qT_{\rm nuc}$ y tomar el límite da (3). No se exige simetría del Hamiltoniano respecto al intercambio ni un estado ligado.

### Dónde deja de ser uniforme

Si se inserta un núcleo de helio en un precursor formado solo por núcleos de hidrógeno, $J_2=\{y\}$ y $W_2=2$. El factor $qN/W_q$ crece con $N$. No es un contraejemplo a la uniformidad: demuestra que esta comparación concreta no basta. Si se permiten precursores arbitrarios, tampoco debe ignorarse el signo del término $T_y$ cuando un núcleo de comparación tiene menor masa por unidad de carga.

Para esos casos quedan dos resultados de v5 adaptables a $q$: el argumento del Teorema 1 da $0\le S_q\le qC_0N^{2/3}$ (la atracción por el núcleo añadido se multiplica por $q$), y el del Teorema 2 da una cota de orden uno multiplicada por $q$ si se verifican las hipótesis de apantallamiento correspondientes. Ninguno prueba uniformidad incondicional para $q>1$. Una línea concreta sería obtener control local alrededor de $y$ sin imponerlo: por ejemplo, demostrar que la pérdida de atracción al distribuir su carga entre varios centros próximos se puede pagar con un error de orden uno, incluidos los costes de cinética y repulsión de los nuevos centros. La mera estabilidad global no da ese control local.

El [desdoblamiento variacional posterior](carga_alta_desdoblamiento.md) desarrolla esa línea: controla los costes de la sustitución y mejora el exponente de $2/3$ a $6/11$, sin resolver todavía la cota de orden uno.

### Sin límite de carga no puede haber una constante común

Incluso en el modelo no relativista, tómese un precursor de $q$ electrones sin núcleos. Su fondo es $0$, por separación de paquetes. Al añadir el núcleo $(q,m)$, una prueba con un electrón en el estado hidrogenoide y los demás al infinito da

$$
E_+\le-\frac{\mu(m)q^2}{2},\qquad \mu(m)=\frac{m}{1+m}.
$$

Luego $S_q\ge\mu(m)q^2/2$. Con $m\ge m_p$ esto diverge al crecer $q$. Una cota común a cargas sin límite queda excluida, pero esta observación no decide el problema de uniformidad en $N$ para un $q$ dado.

## 2. Varios protones: una cota uniforme para cada cantidad fija

La [segunda etapa](cotas_ionizacion_y_carga.md) mejora este telescopaje a una cota lineal en el número de protones, incluso cuando crece, y controla también pasos con carga neta arbitraria. El argumento de abajo solo usa la primera cota refinada.

La comparación del protón en la [cota refinada](cota_refinada.md) no usa neutralidad hasta normalizar la suma de cargas. Para un paso intermedio con carga nuclear final $Q$ y $L\le N$, la ecuación (2) vale con $QS$ a la izquierda y el mismo control de $3T+kT_{\rm nuc}$ a la derecha. El paso queda acotado por $(N/Q)C$, donde $C=B_{\rm el}F(k)$ toma los parámetros comunes a todos los pasos. Las comparaciones de traza parcial valen también en los sectores no neutros.

Si se insertan $p$ protones en un precursor de carga $-p$ con $N\ge p$ para terminar en un sistema neutro, el paso $s$ tiene $Q_s=N-p+s$, $1\le s\le p$. Por telescopaje,

$$
0\le E_{\rm inicial}-E_{\rm final}
\le C\sum_{s=1}^p\frac{N}{N-p+s}
\le Cp\sum_{s=1}^p\frac1s .
$$

Cada cociente es decreciente o constante como función de $N\ge p$, por lo que se evalúa en $N=p$ para la última desigualdad. Para $p$ fijo y $N\to\infty$ la suma de cocientes tiende a $p$. Esto controla la perturbación de composición a orden uno en el tamaño del precursor, pero no impone que los protones terminen ligados ni permite sustituirlos por un núcleo de carga $p$.
