# Fragmentación: enlace estricto y reducción del problema de la carga alta

Se mantiene el modelo exacto de [v5](../entrega/manuscript_v5.md): electrones antisimétricos, núcleos móviles etiquetados sin simetría de intercambio y ausencia de confinamiento o campos externos. Aquí la carga $q$ del núcleo insertado puede ser cualquier entero positivo y su masa cualquier valor finito positivo. No se necesita una cota común de masas o cargas para los resultados **por sistema** de esta nota.

## 1. Dos hechos espectrales usados

**Descomposición terminal.** Tras separar el centro de masa, HVZ identifica el fondo del espectro esencial como el mínimo de las sumas de fondos sobre particiones propias. Si el fondo está estrictamente por debajo, lo realiza un estado ligado interno. Si coincide con el umbral, se toma una partición minimizante y se repite en cada fragmento. Como el número de partículas es finito, se obtiene una partición $\{A_\nu\}$ que realiza exactamente $E=\sum_\nu E(A_\nu)$ y cuyos fragmentos son partículas solas o tienen fondo interno estrictamente por debajo de su umbral de fragmentación. No es necesario decidir si el sistema completo tiene además un autovalor en el umbral. La antisimetría actúa dentro de cada subconjunto electrónico; para probar la desigualdad hacia la suma se antisimetrizan paquetes de soporte separado, como en A.1.

**Atracción entre dos fragmentos de signos opuestos.** Sean $A,B$ dos fragmentos terminales con cargas netas $Q_AQ_B<0$. Entonces

$$
E(A\cup B)<E(A)+E(B). \tag{1}
$$

Una prueba explícita usa una separación $R$ y un radio $R^\alpha$ con $1/2<\alpha<1$. Los estados internos se cortan a esa escala con error de energía exponencialmente pequeño por el decaimiento de los autoestados bajo el umbral. En particular, para un corte suave $\chi$ el error de forma para el estado propio cortado es el coste IMS de $\nabla\chi$, apoyado en la cola. A cada centro de masa se le asigna un paquete del mismo orden de radio: su coste es $O(R^{-2\alpha})=o(R^{-1})$. Para partículas solas se usa solo ese paquete. Los soportes de partículas de fragmentos distintos quedan en dos regiones separadas, de modo que la antisimetrización electrónica no modifica la energía esperada del producto. La expansión uniforme de cada potencial de interacción da $Q_AQ_B/R+O(R^{\alpha-2})$, con constantes para el par fijo. Por tanto el término negativo de orden $R^{-1}$ domina. Esta es una afirmación estricta por sistema, no una estimación uniforme de la distancia a la que domina.

Los ingredientes estándar son HVZ y el decaimiento exponencial bajo el umbral; véanse [Simon, *Geometric Methods in Multiparticle Quantum Systems*](https://doi.org/10.1007/BF01614550), [Teschl, *Mathematical Methods in Quantum Mechanics*](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/) y [Agmon, *Lectures on Exponential Decay*](https://doi.org/10.1515/9781400853076). No se reclama como nuevo el mecanismo de atracción entre fragmentos con carga opuesta.

## 2. La inserción es estrictamente favorable en un precursor negativo

Si la carga neta del precursor es negativa, al menos un fragmento de su descomposición terminal tiene carga negativa. Se une variacionalmente ese fragmento al nuevo núcleo de carga positiva mediante (1), y se dejan todos los demás al infinito. Si $A$ es el fragmento elegido e $y$ el núcleo insertado,

$$
E_+\le E(A\cup\{y\})+\sum_{B\ne A}E(B)
< E(A)+\sum_{B\ne A}E(B)=E_- .
$$

Así, $S_q=E_--E_+>0$ para cada precursor negativo, incluso sin estado ligado del precursor y aunque el producto completo pueda fragmentarse. En particular, $E_+$ queda estrictamente por debajo del canal «precursor más núcleo libre», **no** necesariamente por debajo de todos los canales. Por el mismo argumento, la ionización electrónica de un complejo neutro tiene $I>0$: su sistema con un electrón menos tiene carga neta positiva y puede ligarse estrictamente al electrón que se devuelve. No se obtiene de esto una cota inferior positiva uniforme para $S_q$ o $I$.

## 3. Basta estudiar productos neutros ligados para acotar la ganancia máxima

Si el producto es neutro, en cualquier descomposición terminal que realice su energía todos los fragmentos son neutros: de lo contrario habría dos de signos opuestos, y unirlos según (1) disminuiría la energía por debajo de su propio fondo. Si el producto es en sí un fragmento ligado, se toma la partición trivial.

Sea $A$ el fragmento neutro que contiene el núcleo insertado $y$. El precursor puede disociarse en $A\setminus\{y\}$ y los demás fragmentos del producto. Así,

$$
E_-\le E(A\setminus\{y\})+\sum_{B\ne A}E(B),
\qquad
S_q\le E(A\setminus\{y\})-E(A). \tag{2}
$$

La ganancia de inserción en el sistema original queda dominada por la ganancia en **un solo fragmento neutro con estado ligado interno**. En una clase cerrada bajo esta reducción —por ejemplo, con límites por especie y sin restricción global de composición— el supremo de $S_q$ no cambia si se restringe a los productos con fondo interno estrictamente bajo su umbral. Esto vale aunque el supremo sea infinito; no dice que se alcance ni acota el tamaño del fragmento que contiene a $y$.

### Qué falta para una cota de carga alta

La [comparación para $q>1$](extension_carga.md) ya controla productos ligados que tienen fracción suficiente de núcleos de comparación. Gracias a (2), para cubrir composición arbitraria basta resolver el caso de un **producto neutro ligado** en el que esa fracción tiende a cero. El ejemplo de prueba del método sigue siendo un núcleo de helio en un agregado grande de hidrógeno; los fragmentos espectadores no pueden explicar por sí solos la pérdida de uniformidad. El objetivo técnico es controlar la respuesta electrónica cerca del núcleo insertado en ese producto ligado, sin imponer un perfil de apantallamiento ni obviar la repulsión nuclear. El argumento de HVZ no proporciona esa estimación ni demuestra prioridad frente a resultados previos de enlace molecular.

## 4. Concentrar los protones mejora estrictamente el fondo neutro

**Proposición.** Sea el precursor de carga $-q$, con $q\ge2$ entero. Denótense por $E_{\rm sep}$ y $E_q(m)$ los fondos al añadir, respectivamente, $q$ protones etiquetados o un núcleo puntual de carga $q$ y masa $m$. Si $m\ge m_p/q$, entonces $E_q(m)<E_{\rm sep}$. No se supone que el producto con protones esté ligado como un todo. La afirmación es por sistema; no proporciona un margen uniforme.

**Prueba.** Elíjase una descomposición terminal $\{A_\nu\}$ del producto con protones. Todos sus fragmentos son neutros por §3. Para cada etiqueta añadida $i$, constrúyase una partición modificada: se conserva el protón $i$ con carga $q$ y masa $m$, se borran las otras $q-1$ etiquetas añadidas y se dejan intactas todas las demás partículas. Sea $B_i$ la suma de los fondos de esos fragmentos modificados. La disociación da $E_q(m)\le B_i$ para todo $i$.

Para acotar el promedio de los $B_i$, tómense pruebas normalizadas por separado para los fragmentos originales. En cada elección $i$ se traza sobre las coordenadas borradas y se evalúa el Hamiltoniano de cada fragmento modificado, sin interacciones entre fragmentos. Por el variacional esa suma de esperanzas es al menos $B_i$. Al promediar las $q$ elecciones, las interacciones de las etiquetas añadidas con las demás partículas del mismo fragmento se conservan: cada posición tiene carga $q$ con peso $1/q$. Las repulsiones mutuas de etiquetas añadidas dentro de un mismo fragmento desaparecen por completo. Y la cinética de las etiquetas añadidas se multiplica por $m_p/(qm)\le1$; las otras cinéticas e interacciones no cambian. Se obtiene

$$
\frac1q\sum_{i=1}^q B_i\le E_{\rm sep}-J,
\qquad
J=\sum_\nu\;\sum_{\substack{i<j\ {\rm añadidos}\\ i,j\in A_\nu}}
\big\langle |R_i-R_j|^{-1}\big\rangle_{A_\nu},
$$

donde la esperanza se toma en el estado ligado interno del fragmento original. Para pasar al fondo en el cálculo anterior se usan esos estados internos, con un paquete de centro de masa de cinética arbitrariamente pequeña. Las distancias que entran en $J$ son internas y no dependen del paquete; la esperanza es finita por el dominio de forma coulombiano. Para partículas solas basta el paquete libre. La traza no cambia la antisimetría dentro de cada fragmento porque solo se borran núcleos etiquetados.

Si algún fragmento contiene dos etiquetas añadidas, entonces $J>0$ y la desigualdad estricta ya sigue. Si todas las etiquetas añadidas pertenecen a fragmentos distintos, en la partición modificada para cada $i$ el fragmento que conserva $i$ tiene carga $q-1$, y los otros $q-1$ fragmentos que pierden su etiqueta tienen carga $-1$. Refínese cada fragmento modificado en una descomposición terminal, conservando exactamente $B_i$. Al menos un subfragmento del primero tiene carga positiva, y al menos un subfragmento de uno de los otros tiene carga negativa. Unirlos por (1) y mandar el resto al infinito da $E_q(m)<B_i$ para cada $i$. Por tanto $E_q(m)<q^{-1}\sum_i B_i\le E_{\rm sep}$ también en este caso.
