# Desdoblamiento variacional de un núcleo de carga alta

La pregunta es si añadir un núcleo de carga $q>1$ tiene un coste energético de orden uno para **cualquier** composición del precursor. Esta nota no demuestra esa uniformidad, pero mejora la cota sin restricciones de composición del Teorema 1 de [v5](../entrega/manuscript_v5.md): para $q$ fijo pasa de $O(N^{2/3})$ a **$O(N^{6/11})$**. También aísla una cantidad electrostática local cuya cota uniforme sería suficiente para obtener $O(1)$.

## 1. Resultado y condiciones

Se fija un precursor con $N$ electrones, de carga neta arbitraria, y un entero $q\ge2$. Sean $E_-$ su fondo, $E_q$ el fondo al añadir un único núcleo de carga $q$ y masa finita $m>0$, y $E_{\rm sep}$ el fondo al añadir en su lugar $q$ protones móviles. En los tres sistemas hay los mismos electrones; los núcleos son etiquetados y no se impone simetría nuclear. Se trabaja en unidades atómicas.

Definimos $S_q=E_--E_q$ y $S_{\rm sep}=E_--E_{\rm sep}$. Se mantienen las cotas de cargas y masas **del precursor** necesarias para aplicar la [cota por protones](cotas_ionizacion_y_carga.md) a $S_{\rm sep}$. No hace falta que la masa del núcleo de carga $q$ satisfaga esas condiciones: no se usa en los sistemas intermedios con protones.

Sea $D$ una constante de estabilidad para el sistema con el núcleo de carga $q$, es decir, $T_e+V\ge-D$. Si ese sistema tiene $L$ núcleos y carga nuclear total $Q$, se puede tomar $D=b_q n_*^{1/3}L^{2/3}$ con $n_*=\min\{N,2Q+L\}$, por la ecuación (4) y el corte de ionización de la nota anterior; $b_q$ se calcula con la carga máxima, **incluido** $q$. El corte se usa en cada sección a geometría fija para acotar la forma $T_e+V$ en el sector original de $N$ electrones. No se afirma que los fondos móviles sean iguales al eliminar electrones. Sea $K$ la constante cinética electrónica de Lieb–Thirring. Para $N\ge1$ y cualquier radio $a>0$,

$$
S_q\le S_{\rm sep}+A a^{1/5}+\frac{P}{a^2}+\frac{R}{a},\qquad
A=q(8\pi\eta)^{2/5}(D/K)^{3/5},\quad
P=\frac{5q}{m_p},\quad R=\binom q2\frac{25}{14},\qquad
\eta=\frac{26574848}{79676025}. \tag{1}
$$

Además, si $m\ge m_p/q$, $S_q\ge S_{\rm sep}$. Por tanto (1) acota por ambos lados la diferencia entre la inserción del núcleo único y la de varios protones en ese rango de masas.

Con $a=(10P/A)^{5/11}$, el error de (1) queda explícitamente acotado por

$$
\frac{11}{10}(10P)^{1/11}A^{10/11}
+R\left(\frac{A}{10P}\right)^{5/11}. \tag{2}
$$

La [cota por protón en iones](cotas_ionizacion_y_carga.md) controla $S_{\rm sep}$ por telescopaje, con la cota más específica de neutralización si la carga inicial es $-q$. Para $N=0$ ambos incrementos son cero por repulsión y separación al infinito. Para parámetros y $q$ fijos, el primer término de (2) es $O(n_*^{2/11}L^{4/11})$, y el segundo es $O(n_*^{1/11}L^{2/11})$. Como $Q\le Z_{\max}L$, se obtiene $S_q=O(L^{6/11})$ incluso para iones con $N\gg L$. En productos neutros también se tiene $L\le N$, y se recupera $O(N^{6/11})$. A igualdad de $D$, usar $\eta$ en vez de la cota anterior $\eta=1$ reduce los dos sumandos de (2) por factores $\eta^{4/11}<0{,}671$ y $\eta^{2/11}<0{,}820$, respectivamente. La [reducción a fragmentos ligados](fragmentacion_y_enlace.md) permite aplicar (1) al fragmento neutro que contiene el núcleo de carga $q$ en vez de al producto entero.

## 2. Sustituir el núcleo por paquetes de protones

Sea $\Psi(X,y)$ una prueba normalizada del sistema de carga alta, con $X$ todas las coordenadas salvo la del núcleo añadido. Se usa el paquete radial

$$
g(x)=\sqrt{\frac{15}{2\pi}}\,(1-|x|)_+,\qquad
g_a(x)=a^{-3/2}g(x/a).
$$

La nueva prueba no se obtiene imponiendo que coincidan coordenadas de protones. Para cada centro $y$ se toma el vector no normalizado del sistema con protones

$$
\Phi_y(X,z_1,\ldots,z_q)=\Psi(X,y)\prod_{\ell=1}^q g_a(z_\ell-y),
$$

y se integra $|\Phi_y\rangle\langle\Phi_y|$ respecto a $dy$. Esto da un estado mixto positivo de traza uno. Cada sección es electrónicamente antisimétrica y las derivadas en $X$ actúan igual que en $\Psi$. El centro $y$ es ahora un parámetro, no una coordenada dinámica del sistema con protones. Por tanto se pierde, a favor de la cota superior de su energía, la cinética $T_y$ del núcleo original. No se presupone que exista un estado ligado para construir estas pruebas.

Por el teorema de Newton, si $\rho_a=|g_a|^2$ y $w_a(r)=r^{-1}-(\rho_a*|\cdot|^{-1})(r)$, entonces

$$
0\le w_a(r)\le\frac{\mathbf 1_{\{r<a\}}}{r}.
$$

El potencial fuera de la bola es exactamente el mismo que el de un punto. En el interior, la repulsión con cada núcleo original se reduce y la atracción con cada electrón se debilita. Escribiendo $R_j$ para las posiciones de los núcleos originales y $Z_j$ para sus cargas, el coste electrostático externo exacto es $q\mathcal M_a[\Psi]$, donde

$$
\mathcal M_a[\Psi]=
\left\langle
\sum_{i=1}^N w_a(|x_i-y|)
-\sum_{j\ {\rm original}} Z_j w_a(|R_j-y|)
\right\rangle_\Psi . \tag{3}
$$

La cinética de cada paquete es $5/(m_p a^2)$, ya que $\int|\nabla g|^2=10$. Dos paquetes independientes centrados en $y$ tienen repulsión promedio $25/(14a)$. En efecto, para $r\le1$ el potencial de $\rho_1$ es $5/2-5r^2+5r^3-(3/2)r^4$ por Newton, y su promedio bajo la distribución radial $30r^2(1-r)^2\,dr$ es $25/14$. El variacional da

$$
E_{\rm sep}\le \langle H_q\rangle_\Psi-T_y+\frac P{a^2}+\frac Ra+q\mathcal M_a[\Psi]. \tag{4}
$$

Para una cota sin hipótesis locales, se descarta la contribución negativa en (3). En cada sección electrónica condicionada a todas las coordenadas nucleares, la desigualdad de [Lieb–Thirring](https://arxiv.org/abs/2203.06051) y Hölder dan un control por $\|w_a\|_{5/2}(t_e/K)^{3/5}$. El dominio $H^1$ y la antisimetría de cada sección se justifican como en §3 de v5; Jensen permite integrar esas cotas y sustituir $t_e$ por $T_e$. Para $s=r/a<1$, el polinomio de Newton calculado arriba da $r w_a(r)=(1-s)^4(1+3s/2)$. Por tanto,

$$
\|w_a\|_{5/2}^{5/2}
=4\pi a^{1/2}\int_0^1 s^{-1/2}(1-s)^{10}(1+3s/2)^{5/2}\,ds
\le 8\pi\eta\,a^{1/2}.
$$

donde se sube el último exponente a $3$ y se integra el polinomio: $\eta=\int_0^1(1-t^2)^{10}(1+3t^2/2)^3\,dt$ mediante $s=t^2$. Una sucesión final virializada satisface $T_e\le T=-\langle H_q\rangle_\Psi\le D$. El límite en (4) y $-T_y\le0$ dan (1). El equilibrio que produce $6/11$ enfrenta el coste de localizar los protones, proporcional a $a^{-2}$, con la pérdida de atracción electrónica estimada por $D^{3/5}a^{1/5}$. La repulsión mutua añade un término de orden menor en esa elección.

Las mismas cotas superiores (1) y (2) valen para la inserción de una **fuente puntual fija** en el origen. En ese caso se adhieren los paquetes directamente en el origen, sin integrar en $y$ ni restar $T_y$; una dilatación de todas las coordenadas restantes alrededor del origen conserva la homogeneidad necesaria para el virial.

## 3. Comparación inversa e hipótesis local suficiente

**De varios protones a un núcleo.** En una prueba del sistema con $q$ protones se elige uniformemente uno de esos protones, se traza sobre las coordenadas de los otros $q-1$, se convierte el seleccionado en el núcleo de carga $q$ y se toma la mezcla de las $q$ elecciones. El cambio de carga no modifica el dominio de forma. La interacción promedio con el precursor queda exactamente igual: cada posición recibe carga $q$ con peso $1/q$. Desaparecen las repulsiones mutuas entre protones. La cinética promedio para la coordenada conservada es $m_p/(qm)$ por la suma de las cinéticas de los protones. Si $m\ge m_p/q$, no excede a la original. Por el variacional, $E_q\le E_{\rm sep}$. La [prueba por fragmentación](fragmentacion_y_enlace.md#4-concentrar-los-protones-mejora-estrictamente-el-fondo-neutro) da $E_q<E_{\rm sep}$ para el producto neutro, aun cuando la repulsión mutua pueda desaparecer al disociarse en el sistema con protones.

**Qué bastaría para una cota uniforme.** Por (4), para un radio común $a>0$ bastaría demostrar una cota superior de orden uno sobre $\liminf_{\Psi\to E_q}\mathcal M_a[\Psi]$ —en el sentido de encontrar, para cada sistema, una sucesión minimizante con $\liminf$ acotado por una misma constante—. Se puede apuntar más directamente a $q\mathcal M_a-T_y$ si se retiene la cinética en (4). A diferencia de la hipótesis del Teorema 2 de v5, no hace falta controlar el exceso de carga a todos los radios grandes: el potencial coincide exactamente fuera de la bola. Y no es necesario acotar el número de electrones separado de los núcleos cercanos: ambos entran con signos opuestos en (3). La cota de Lieb–Thirring global solo controla la parte electrónica por $O(N^{3/5})$ a radio fijo; **no se ha probado aquí la cancelación local uniforme**.

El próximo problema concreto es estimar (3) en un producto neutro ligado con un solo núcleo de carga alta, empezando por helio en un agregado de núcleos de hidrógeno. Esta nota establece una mejora respecto a v5, pero no afirma prioridad bibliográfica ni una cota química universal.

La [revisión posterior](revision_y_lineas_abiertas.md) demuestra que la inserción de una carga distribuida con ese perfil ya tiene cota uniforme. Para volver al núcleo puntual basta comparar dos fondos espectrales, sin exigir un control del momento local en cada estado minimizante.
