# Cotas de inserción, ionización y neutralización

Se mantiene el modelo coulombiano no relativista, en vacío, con núcleos móviles y etiquetados del [manuscrito v5](../entrega/manuscript_v5.md). No se supone que el fondo espectral se alcance. La neutralidad no se exige salvo donde se indique. Las energías se expresan en hartrees.

## 1. Un presupuesto común para todas las separaciones de una partícula

Sea $E=E(N,\mathcal Z)$ el fondo espectral, con $N\ge1$ electrones y lista nuclear $\mathcal Z$. Definimos la primera energía de ionización electrónica $I=E(N-1,\mathcal Z)-E$ y los costes de extraer núcleos individuales $G_j=E(N,\mathcal Z\setminus j)-E$. Ambos comparan con una partícula libre; $I,G_j\ge0$, también en un umbral de fragmentación.

**Proposición.** Para todo sistema de este modelo,

$$
\boxed{\;\sum_j G_j+NI\le -3E.\;} \tag{1}
$$

En una prueba de energía $E+\varepsilon$ denotemos por $d_a$ el negativo de la energía esperada que se elimina al borrar la partícula $a$. La traza parcial da $G_j\le d_j+\varepsilon$ y, para cada etiqueta electrónica $i$, $I\le d_i+\varepsilon$. Al sumar sobre las $N+L$ partículas, cada energía cinética aparece una vez y cada interacción de dos cuerpos aparece dos veces:

$$
\sum_a d_a=-T-2V=3T
$$

en la sucesión virializada de A.2, con $T\to -E$. Para $E<0$ eso prueba (1); si $E=0$, todos los costes son cero por monotonía al añadir partículas y por $E_{\rm reducido}\le0$. El coeficiente 3 depende de la homogeneidad de la interacción de Coulomb y de la cinética cuadrática. El lado izquierdo es una suma de diferencias espectrales a partir de **la misma** composición inicial, no la energía de quitar varias partículas consecutivamente.

### Consecuencia para el Teorema 4

En la [cota refinada](cota_refinada.md), la eliminación electrónica permite conservar $-NI$ en el presupuesto nuclear: $\sum_j d_j\le3T-NI+N\varepsilon$. Así, con carga nuclear final $Q=\sum_jz_j$ y $S$ la ganancia de insertar el protón,

$$
QS+NI\le (3+k)(-E)-k\frac{E^2}{D}
\le F(k)D, \tag{2}
$$

para cualquier $D>0$ con $T_e+V\ge-D$ uniformemente en la geometría final. Aquí $k$ y $F$ son los de la cota refinada. En efecto, la suma ponderada de los intercambios da $QS+NI\le3T+kT_{\rm nuc}+(N+2Q)\varepsilon$. La desigualdad escalada $sT_e+V\ge-D/s$ implica $T_{\rm nuc}\le T-T^2/D$, y $T\to-E$. Para un núcleo de carga $q$ en las familias de la [extensión](extension_carga.md), el mismo cálculo da (2) con $QS$ reemplazado por $(W_q/q)S_q$ y $k$ por $k_q$; no elimina el factor de composición.

Si el producto es neutro y solo contiene isótopos de hidrógeno, $Q=N$ y $k=0$. Entonces

$$
\boxed{\; S+I\le 3\,\frac{-E}{N}.\;} \tag{3}
$$

Esto sí puede dar una cota de decenas de eV para un sistema concreto **si** se tienen cotas certificadas de $-E/N$ e $I$. Por ejemplo, $-E/N\le0{,}585$ Ha e $I\ge0{,}565$ Ha implican $S\le1{,}190$ Ha, es decir, $32{,}38$ eV. En $\mathrm H_2$, los valores espectroscópicos de [disociación](https://doi.org/10.1063/1.3120443) e [ionización](https://webbook.nist.gov/cgi/cbook.cgi?ID=C1333740&Mask=20#Ion-Energetics), junto con el umbral de dos átomos H, dan una referencia de aproximadamente $32{,}1$ eV al aplicar la fórmula. Su función aquí es ilustrar la escala: los datos experimentales no constituyen certificación del Hamiltoniano no relativista. El valor de inserción de $\mathrm H^-+\mathrm H^+$ de v5 es aproximadamente $17{,}32$ eV. No se ha obtenido una cota común de $32$ eV para todos los agregados de hidrógeno.

Por separado, (1) muestra que $I\le3(-E)/N$. En productos neutros con cargas nucleares acotadas, esto da una cota $O(1)$ para la primera ionización, uniforme también en las masas nucleares, porque la estabilidad electrónica no usa su cinética. No implica el mismo resultado para núcleos a geometría fija no optimizada: allí no se puede virializar escalando todas las coordenadas. Tampoco resuelve la [conjetura atómica de ionización](https://arxiv.org/abs/2206.15393), que permite que la carga de un solo núcleo crezca sin límite.

## 2. Una cota uniforme por protón, incluso para iones muy negativos

La estabilidad de Baxter–Lieb–Thirring de la [nota anterior](cota_refinada.md), antes de usar $L\le N$, da para núcleos fijos y $n\ge1$ electrones

$$
T_e+V\ge-b\,n^{1/3}L^{2/3},\qquad
b=\frac{3(2Z_{\max}+1)^2}{K}\left(\frac{c}{2}\right)^{2/3},
\quad c=\frac{\pi^2}{2}\left(\frac35\right)^{3/2}. \tag{4}
$$

No conviene usar $n=N$ sin más si sobran muchos electrones. Por el [teorema de máxima ionización de Lieb](https://doi.org/10.1103/PhysRevA.29.3018), a geometría fija no hay estado ligado con $n\ge2Q+L$. El HVZ de núcleos fijos sitúa el fondo esencial en $E^{\mathbf R}_{n-1}$, pues los electrones que escapan no se ligan entre sí. Por tanto $E^{\mathbf R}_n=E^{\mathbf R}_{n-1}$ por encima de ese corte. Al iterar se puede usar en (4) el número efectivo $n_*=\min\{N,2Q+L\}$, empleando deliberadamente el corte entero no estricto más conservador. El coste repulsivo de los núcleos fijos se mantiene en todos esos fondos y las coincidencias nucleares son irrelevantes al aplicar la desigualdad para casi toda configuración.

La cota $D=b\,n_*^{1/3}L^{2/3}$ vale en las secciones electrónicas y, al integrarlas, en el problema móvil. No se está aplicando a núcleos móviles el teorema de ionización de núcleos fijos. La comparación previa sí es móvil y da, al descartar $NI$ de (2),

$$
0\le S\le bF(k)
\left(\frac{\min\{N,2Q+L\}}{Q}\right)^{1/3}
\left(\frac LQ\right)^{2/3}
\le 3^{1/3}bF(k). \tag{5}
$$

La última desigualdad usa $L\le Q$ y sirve tanto para iones positivos como negativos, sin relación previa entre $N$ y $Q$. Cuando la carga final es neutra se recupera una cota no mayor que $bF(k)$. Para $N=0$ el incremento es cero por repulsión y separación al infinito. Todas las masas y cargas siguen sujetas a las hipótesis que acotan $k$ y $b$; la nueva uniformidad es respecto de la **carga neta**, no respecto de esos parámetros.

### Neutralización con un número variable de protones

Si $p\le N$ protones neutralizan un precursor de carga $-p$, con parámetros comunes a todos los pasos, la fórmula (5) da

$$
\begin{aligned}
0\le E_{\rm inicial}-E_{\rm final}
&\le bF(k)\sum_{s=1}^p
  \min\left\{\left(\frac{N}{N-p+s}\right)^{1/3},\,3^{1/3}\right\}\\
&\le bF(k)\,p\left(\frac32-\frac12\,3^{-2/3}\right).
\end{aligned} \tag{6}
$$

Para la última línea se maximiza cada cociente en $N=p$ y se acota la suma por la integral de la función decreciente $\min\{x^{-1/3},3^{1/3}\}$ en $[0,1]$, multiplicada por $p$. El factor es aproximadamente $1{,}260$, frente al crecimiento armónico del [telescopaje anterior](extension_carga.md). La mejora es lineal en $p$, aun si $p$ crece con el tamaño del sistema. No requiere que ninguno de los protones se quede ligado a un sitio concreto y no representa a un único núcleo de carga $p$.

**Balance.** La primera mejora relaciona observables del mismo Hamiltoniano y puede dar una cota de escala química con entradas certificadas. La segunda amplía la clase de precursores bajo control uniforme. La estimación explícita para un protón en la clase completa del Teorema 4 sigue siendo demasiado grande para predecir protonaciones; ni (1) ni (5) prueban cuánto puede afinarse esa constante universal.
