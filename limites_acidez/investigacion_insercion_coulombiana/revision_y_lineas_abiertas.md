# Revisión de las demostraciones y líneas abiertas

Se revisaron las extensiones del [modelo de v5](../entrega/manuscript_v5.md) sin modificar los archivos enviados. «Comprobado» significa que se rehízo la derivación dentro del modelo con sus resultados externos explícitos; no significa revisión por pares ni prioridad verificada.

## 1. Qué queda demostrado y con qué alcance

| Resultado | Comprobación y límite |
| --- | --- |
| [Teorema 4 refinado](cota_refinada.md) | Al borrar solo el núcleo, se conserva el número de electrones. La suma de extracciones está acotada por $3T+N\varepsilon$ tras imponer $V=-2T$. El intercambio ponderado da la suma con peso total $N$, y escalar solo el coeficiente electrónico, mediante una dilatación de todas las coordenadas, da $T_{\rm nuc}\le T-T^2/(B_{\rm el}N)$. Se verificaron el máximo de $F$ y el corte de Baxter. Con los parámetros de v5, la cifra ilustrativa es $296\,692$ eV, no un valor químico. |
| [Inserción y primera ionización](cotas_ionizacion_y_carga.md) | Al borrar una sola partícula cada término cinético aparece una vez y cada interacción dos veces. Esto da $\sum_jG_j+NI\le-3E$, también si $E=0$, pues entonces todos los fondos reducidos son cero. Retener $NI$ en la suma de intercambio da la cota conjunta. En hidrógeno, $S+I\le3(-E)/N$; los $32{,}1$ eV de $\mathrm H_2$ son una ilustración con datos espectroscópicos, no una cota certificada para el Hamiltoniano. |
| [Protones en iones y neutralización](cotas_ionizacion_y_carga.md) | El corte $2Q+L$ de [Lieb](https://doi.org/10.1103/PhysRevA.29.3018) se aplica a los Hamiltonianos electrónicos a geometría fija, no al Hamiltoniano móvil. HVZ identifica el umbral de pérdida de un electrón con $E_{n-1}^{\mathbf R}$; la ausencia de enlace bajo ese umbral basta para iterar la igualdad. Integrar la cota electrónica sobre las secciones nucleares permite volver a la prueba móvil. Se recupera una cota por protón independiente de la carga neta y una cota lineal al neutralizar con $p$ protones. |
| [Enlace estricto y reducción a un fragmento](fragmentacion_y_enlace.md) | HVZ y la atracción $Q_AQ_B/R$ entre fragmentos terminales de signos opuestos prueban $S_q>0$ para cada precursor negativo. La cinética de los paquetes de centro de masa es $o(R^{-1})$, y la truncación de los autoestados internos con brecha tiene error menor que $R^{-1}$. Para un producto neutro se puede reducir el supremo a fragmentos neutros ligados que contengan al núcleo insertado, en clases cerradas bajo la reducción. No se obtiene una brecha uniforme ni enlace del producto entero. |
| [Ventaja estricta frente a protones separados](fragmentacion_y_enlace.md#4-concentrar-los-protones-mejora-estrictamente-el-fondo-neutro) | Para $q\ge2$ y $m\ge m_p/q$, el producto neutro cumple $S_q>S_{\rm sep}$. Si dos protones añadidos comparten fragmento, se ahorra una repulsión interna positiva. Si todos están en fragmentos distintos, la concentración produce fragmentos de signos opuestos que se ligan estrictamente. No se obtiene una cota uniforme sobre la diferencia. |
| [Carga mayor con composición favorable](extension_carga.md) | La condición $m_j/z_j\ge m/q$ es exactamente la necesaria para que el término en $T_y$ que se descarta en ese intercambio sea no positivo. Se corrigió un **signo de suma omitido delante del término en $\varepsilon$** en la fórmula intermedia. La cota final no cambia. El factor $N/W_q$ sigue siendo necesario en este argumento. |
| [Carga mayor por desdoblamiento](carga_alta_desdoblamiento.md) | La sección en $y$ es un vector de forma para casi todo $y$ y se integra como mezcla de traza uno. Newton conserva el potencial fuera de la bola, y la repulsión entre dos paquetes es $25/(14a)$. Usar el perfil exacto de $w_a$ reduce más de un 32 % el coeficiente dominante de la cota optimizada anterior. Con $L$ núcleos el corte electrónico da $O(L^{6/11})$ a $q$ fijo incluso para iones arbitrarios, y la cota vale también para la fuente puntual fija. El exponente no se ha demostrado óptimo. |

Para comprobar el signo corregido, escribamos $b=z_j-q>0$ y $\xi=\delta T+\delta V+\varepsilon\ge0$. El miembro derecho de la fórmula corregida menos $(z_j/q)(-T_y-qU_y+\varepsilon)$ es exactamente $(z_j/b)\xi$. El último sumando, $(z_j/q+z_j/b)\varepsilon$, no multiplica el término de repulsión mutua. Se usaban ya esos coeficientes de error al sumar sobre las etiquetas.

## 2. Un caso que sí se cierra: inserción uniforme de una carga distribuida

Fijemos $q\ge2$ y un radio $a>0$, comunes para una familia de precursores de carga $-q$ que satisfacen las hipótesis de la cota por protones. Sean $g_a$ el paquete compacto del [desdoblamiento](carga_alta_desdoblamiento.md), $u_a=|g_a|^2*|\cdot|^{-1}$ y $w_a(r)=r^{-1}-u_a(r)$. Definamos $E_{q,a}^{\rm suave}$ como el fondo obtenido al añadir una **fuente fija** en el origen, de carga total $q$, que interactúa mediante $q u_a$ con el signo correspondiente a cada partícula. No se añade autoenergía de la fuente. Los núcleos originales siguen siendo móviles y etiquetados.

**Proposición.** Si $S_{\rm sep}$ es la ganancia al añadir $q$ protones móviles, entonces

$$
0\le E_- - E_{q,a}^{\rm suave}
\le S_{\rm sep}+\frac{5q}{m_p a^2}+\frac{25}{14a}\binom q2 . \tag{1}
$$

En particular, el lado derecho es uniforme en el tamaño para $q,a$ fijos.

**Demostración.** Para la desigualdad izquierda se aleja del origen el precursor entero usando vectores de soporte compacto; la interacción con la fuente tiende a cero. Para la derecha se toma una prueba del Hamiltoniano suavizado y se le adjuntan $q$ paquetes $g_a$, todos centrados en el origen. Su interacción con las partículas originales es exactamente la de la fuente: la suma de sus densidades medias es $q|g_a|^2$. Los únicos costes nuevos son la cinética de los paquetes y sus repulsiones mutuas. Así $E_{\rm sep}\le E_{q,a}^{\rm suave}+5q/(m_p a^2)+(25/(14a))\binom q2$. La cota por protones acota $E_--E_{\rm sep}$ y da (1).

### Reducción exacta del problema pendiente

Sea $E_q(m)$ el fondo con el núcleo puntual móvil de masa $m$. Para toda masa fija, acotar uniformemente la ganancia puntual equivale a acotar **por arriba** la diferencia $E_{q,a}^{\rm suave}-E_q(m)$:

$$
E_--E_q(m) =
\underbrace{E_--E_{q,a}^{\rm suave}}_{\text{entre cero y una constante uniforme}}
+\big(E_{q,a}^{\rm suave}-E_q(m)\big).
$$

El perfil suave y el puntual solo difieren a distancias menores que $a$. No se necesita justificar aquí un límite a radio cero. También se puede trabajar con el fondo $E_{q,0}^{\rm fijo}$ del núcleo **puntual** fijo en el origen, manteniendo móviles los otros núcleos. Para todo $m>0$, $E_{q,0}^{\rm fijo}\le E_q(m)$: se descarta su cinética y se usa la equivalencia por traslación de todas las secciones en $y$. Además, para **cada sistema fijo**, $E_q(m)\downarrow E_{q,0}^{\rm fijo}$ cuando $m\to\infty$. Para ver la desigualdad en el otro sentido, dada una prueba $\psi(X)$ de la fuente puntual fija, se usa $\psi(X-y)\phi(y)$, con $\|\phi\|_2=1$. Aquí $X-y$ resta $y$ de todas las posiciones originales. La energía del resto se conserva y la cinética adicional es $O(m^{-1})$ para esas pruebas fijas. No se intercambia el límite en $m$ con el del tamaño. Una cota uniforme en **todas** las masas de inserción equivale, por tanto, a acotar el coste de concentrar la fuente fija desde $u_a$ a $1/r$. Para una sola masa de inserción, la comparación fija proporciona una condición suficiente.

## 3. Qué control local hay que demostrar y qué no basta

Si $n_e(r)$ y $Q_{\rm orig}(r)$ cuentan en esperanza los electrones y la carga de los núcleos originales dentro de radio $r$ alrededor de $y$, y $F_a(r)=\int_{|x|\le r}|g_a(x)|^2\,dx$, Newton da $-w_a'(r)=(1-F_a(r))/r^2$ para $0<r<a$. Por Tonelli aplicado a cada signo por separado,

$$
\mathcal M_a
=\int_0^a\frac{1-F_a(r)}{r^2}
\big[n_e(r)-Q_{\rm orig}(r)\big]\,dr . \tag{2}
$$

No se necesita controlar todos los radios ni acotar ambas densidades por separado. Por ejemplo, una cota uniforme $n_e(r)-Q_{\rm orig}(r)\le C r^{1+\delta}$ en $0<r<a$, con $\delta>0$, sería suficiente: da $\mathcal M_a\le Ca^\delta/\delta$. Una cota sobre la diferencia de fondos de §2 es un objetivo equivalente al problema inicial y no exige demostrar este control en los minimizadores.

**Obstrucción a usar solo estimaciones extensivas.** A radio fijo, existen estados de prueba neutros con $T=O(N)$ y $|\langle V\rangle|=O(N)$ pero $\mathcal M_a\to+\infty$. También, al radio $a_N=N^{-3/11}$ que aparece al optimizar el desdoblamiento, se pueden construir estados así con $\mathcal M_{a_N}\ge cN^{6/11}$.

Para ver ambos casos, localícese el núcleo $y$ en una bola de radio $a/16$ y colóquense $k$ electrones en orbitales de soportes disjuntos dentro de una bola de radio $a/8$ alrededor del mismo origen. Una cuadrícula de paso comparable a $a/k^{1/3}$ permite obtener la cinética $O(k^{5/3}/a^2)$. En todo el soporte de esos pares, $|x_i-y|<a/4$ y $w_a(|x_i-y|)\ge(4-5/2)/a$, usando $u_a(0)=5/(2a)$ y la monotonía radial de $u_a$. Se ponen los demás electrones y todos los núcleos originales en paquetes de radio fijo separados de la bola y entre sí por distancias de orden $N^3$ o mayores. Se pueden usar $N-q$ núcleos originales de hidrógeno y un determinante de Slater para conservar la antisimetría. La carga nuclear original no contribuye al momento, luego $\mathcal M_a\ge 3k/(2a)$. La atracción interna es $O(k/a)$ si se eligen los orbitales en una región a distancia comparable a $a$ del soporte de $y$; la repulsión electrónica es $O(k^2/a)$ por el conteo de capas de la cuadrícula (hay $O(s^2)$ vecinos a $s$ pasos). Para radio fijo tómese $k=\lfloor N^{1/2}\rfloor$; para $a=a_N$ tómese $k=\lfloor N^{3/11}\rfloor$. En ambos casos la cinética de los demás paquetes y la cinética de $y$ quedan en $O(N)$. Las interacciones exteriores son $O(N^2/N^3)$.

Estos estados **no son sucesiones minimizantes**. No refutan la uniformidad ni establecen que $6/11$ sea óptimo para $S_q$; muestran por qué no basta mejorar constantes en un argumento que solo usa $T=O(N)$ y $|\langle V\rangle|=O(N)$ para acotar (2).

## 4. Resultados cerrados adicionales

### 4.1 Simetría nuclear: cota por abundancia del isótopo insertado

Para cada especie nuclear, con carga y masa iguales dentro de la especie, impóngase simetría bosónica o antisimetría fermiónica en sus coordenadas, incluidos los espines si se modelan. No se impone un sector adicional de espín total. Sea $h$ el número de núcleos de la especie insertada en el producto, $E$ el fondo final en ese espacio, $S=E_--E$ la ganancia de inserción con número de electrones fijo e $I$ la primera ionización del producto. Entonces

$$
0\le S,\qquad hS+NI\le 3|E|. \tag{3}
$$

**Prueba.** La traza parcial conserva la simetría o antisimetría de las etiquetas retenidas de cada especie: casi toda sección en la coordenada borrada pertenece al subespacio de las restantes. En sentido inverso, al añadir una partícula libre en un paquete disjunto, se aplica el simetrizador o antisimetrizador de su especie. Las distintas asignaciones al paquete remoto tienen soportes separados y la misma energía esperada, de modo que el principio variacional da fondo no mayor que el del resto. Esta es la construcción de A.1, aplicada también a las especies nucleares. La dilatación que impone $2T+V=0$ preserva todos estos subespacios. Totalizar las extracciones da entonces $\sum_jG_j+NI\le3|E|$, como en la [regla de suma](cotas_ionizacion_y_carga.md). Para las $h$ etiquetas de la especie insertada, el fondo reducido es exactamente $E_-$; por tanto $G_j=S$. Para las otras, $G_j\ge0$. Si $E=0$, nuevamente todos los costes son cero.

En un producto neutro con cargas acotadas, $|E|\le BN$ por estabilidad electrónica, sin exigir masas nucleares superiores acotadas. Si $h/N\ge f>0$, se obtiene $S\le3B/f$. Para un solo isótopo de hidrógeno, $h=N$ y se recupera $S+I\le3|E|/N$ en ambos tipos de sector. No basta contar todos los isótopos de carga uno juntos: en (3) solo se cuentan los de la especie insertada. Para una especie arbitrariamente diluida no se obtiene $O(1)$.

**Contraejemplo al intercambio entre especies en un sector fijo.** Sean $j,k$ dos núcleos fermiónicos de una misma especie e $y$ de otra. Tómense orbitales suaves normalizados $a,b,c$ de soportes disjuntos y el vector $c(y)[a(R_j)b(R_k)-b(R_j)a(R_k)]/\sqrt{2}$. Es antisimétrico bajo $j\leftrightarrow k$. Tras intercambiar $y$ y $R_j$, su soporte exige $R_j$ en el soporte de $c$ y $R_k$ fuera de él. Intercambiar ahora $j,k$ da un vector de soporte disjunto. No puede ser su negativo ni el mismo vector. Con el signo $+$ en el vector inicial se obtiene el mismo contraejemplo para el sector bosónico. Esto refuta la admisibilidad del intercambio en general, **no** la posible existencia de una cota por un método distinto.

### 4.2 Referencias analíticas con masas finitas

**Hidrógeno atómico (exacto).** Un electrón libre tiene fondo cero. Tras añadir un protón, la separación del centro de masa da el Hamiltoniano hidrogenoide de masa reducida $\mu_p=m_p/(1+m_p)$. Por tanto $S=I=\mu_p/2$ Ha, unos $13{,}598$ eV. Este es un valor exacto dentro del modelo y una comprobación de (3), no una cota para moléculas.

**Hidruro más protón (cota certificada, conservadora).** En cada configuración de los dos protones, la parte de un electrón es el promedio de dos Hamiltonianos de un centro de carga dos, cada uno de fondo $-2$ Ha. Al sumar sobre los dos electrones y retener solo que la cinética nuclear y las repulsiones son no negativas, $E(\mathrm H_2)\ge-4$ Ha. Por el canal $\mathrm H+e^-$, $E(\mathrm H^-)\le-\mu_p/2$. Así $0<S\le4-\mu_p/2$ Ha, aproximadamente $95{,}25$ eV; la desigualdad estricta izquierda sigue del [enlace de cargas opuestas](fragmentacion_y_enlace.md). Este certificado no usa números espectroscópicos ni presupone enlace del hidruro. No certifica el valor ilustrativo de $32{,}1$ eV. Afinarlo requeriría dos pares de cotas espectrales compatibles para $\mathrm H_2$ y $\mathrm H_2^+$, o una mejor comparación directa con $\mathrm H^-$.

**Inserción de carga dos en dos electrones libres.** El precursor tiene fondo cero. Para un núcleo de masa $m$, sea $\mu=m/(1+m)$. En coordenadas electrónicas relativas al núcleo, la cinética interna consta de $-\Delta_{r_i}/(2\mu)$ y el término cruzado $-\nabla_{r_1}\cdot\nabla_{r_2}/m$. Una prueba con ambos electrones en el orbital normalizado $(\alpha^3/\pi)^{1/2}e^{-\alpha r}$ y espín singlete tiene término cruzado nulo (el promedio del gradiente de cada orbital real es cero). Su energía es $\alpha^2/\mu-4\alpha+5\alpha/8$: para la repulsión, Newton y la densidad radial $p_\alpha(r)=4\alpha^3 r^2e^{-2\alpha r}$ dan $2\int_0^\infty p_\alpha(r)r^{-1}\int_0^r p_\alpha(s)\,ds\,dr=5\alpha/8$. Minimizar en $\alpha$ da $E_2(m)\le-729\mu/256$. Al otro lado, fijar la posición nuclear en las secciones, omitir su cinética y descartar la repulsión electrónica da $E_2(m)\ge-4$. Por tanto

$$
\frac{729\mu}{256}\le S_2\le4 \qquad\text{(Ha)}.
$$

Es un intervalo analítico para un precursor concreto, no una prueba uniforme en composición para el helio.

### 4.3 Dos inferencias descartadas

- **Una ganancia estricta en cada sistema no da una brecha uniforme en la masa.** Para carga fija $q$ y un precursor de $q$ electrones libres, a posiciones electrónicas fijas se escribe $T_y-q\sum_i|y-x_i|^{-1}$ como la suma de $q$ formas de un centro, cada una con $1/q$ de la cinética de $y$. Cada forma tiene fondo $-m q^3/2$ por el problema hidrogenoide (masa efectiva $mq$). Las formas restantes son no negativas, por lo que $E_q(m)\ge-mq^4/2$. Así $0<S_q(m)\le mq^4/2\to0$ al llevar $m\downarrow0$. Esto refuta una brecha positiva común si se permiten todas las masas finitas positivas. No dice nada de una brecha común con $m\ge m_p$.
- **Los límites extensivos y $S=O(1)$ no implican un límite de inserción.** Como contraejemplo a esa inferencia, tómense $E_{-,n}=-n$ y $E_{+,n}=-n-c_n$, con $c_n=1$ para $n$ par y $c_n=2$ para $n$ impar. Ambas energías tienen el mismo límite por partícula, y $S_n\in[1,2]$ pero no converge. Son sucesiones numéricas, no fondos de Hamiltonianos coulombianos construidos aquí. Se cierra la inferencia abstracta; un límite físico requiere un modelo de volumen, condiciones de contorno y una definición de defecto.

## 5. Una sonda adicional: control a radio fijo y límite del argumento

Sea $\Psi$ una prueba de energía a lo sumo $E_q(m)+\varepsilon$ para el producto con núcleo puntual de carga $q$ en la coordenada $y$. Supóngase $m\ge m_p$ y que el producto satisface las hipótesis de la [cota uniforme para añadir un protón](cotas_ionizacion_y_carga.md), incluyendo la masa de $y$ entre las de los núcleos de carga mayor. Para un $q$ y una masa $m$ fijos esa última inclusión no requiere ninguna hipótesis nueva sobre el número de partículas. Sea $C_p$ la cota común de ganancia de ese protón adicional.

**Proposición.** La atracción neta del precursor sobre una carga unitaria suavizada y centrada en $y$, sin contar el núcleo $y$ mismo, satisface

$$
\mathcal U_a[\Psi]:=\left\langle\sum_i u_a(|x_i-y|)
  -\sum_{j\ {\rm original}} Z_j u_a(|R_j-y|)\right\rangle_\Psi
\le C_p+\varepsilon+
\frac{5}{a^2}\!\left(\frac1{m_p}+\frac1m\right)+\frac{5q}{2a}.
$$

**Prueba.** En el sistema con un protón extra en la coordenada $z$ úsese $\Psi\,g_a(z-y)$. El término cinético de $z$ aumenta en $5/(m_p a^2)$ y el de $y$ en $5/(ma^2)$. En este último el término cruzado se anula al integrar $z$, porque $g_a$ es real y $\int g_a\nabla g_a=0$. La interacción del protón extra es $-\mathcal U_a+q u_a(0)$ y $u_a(0)=5/(2a)$. La energía esperada debe quedar por encima del fondo con protón extra, que a su vez es al menos $E_q(m)-C_p$. Reordenar da el resultado.

Esto prueba uniformidad para cada radio positivo, incluso sobre sucesiones minimizantes. Sin embargo, encoger el radio no la transfiere a la fuente puntual: el lado derecho diverge como $a^{-2}$. Tampoco se puede restar una cota superior para $\mathcal U_a$ de una cota superior para otro radio y deducir una cota para su diferencia. La comparación con una sonda, sin un argumento nuevo sobre la escala pequeña, no cierra el coste puntual–suave. Este resultado no descarta un uso más fuerte de la optimalidad local.

**Contraejemplo a combinar solo las cotas de la sonda y las cotas extensivas.** Incluso haciendo valer la desigualdad de la sonda para **todos** los radios $a>0$ con $C_p+\varepsilon$ reemplazado por cero, esas desigualdades y $T,|\langle V\rangle|=O(N)$ no implican una cota uniforme para $\mathcal M_a$ a radio fijo.

Para demostrarlo, fijemos $q,m$ y escribamos $b=N^{-3/11}$ y $k=\lfloor c/b\rfloor$, para una constante $0<c\le(2/5)(m_p^{-1}+m^{-1})$. Coloquemos $y$ en $|y|<b/32$, $k$ electrones en la corona $b/8<|x|<b/4$ y $k$ protones en $3b/4<|R|<b$. En cada corona se pueden elegir paquetes en una cuadrícula con separación comparable a $b/k^{1/3}$, como en §3. Para cada uno de los $N-q-k$ protones restantes, colóquese un electrón en un orbital con la misma densidad espacial en una región remota propia. Las contribuciones medias de estos pares a cualquier potencial de sonda y a $\mathcal M_a$ se cancelan exactamente, ya que el estado de $y$ es independiente. Los $q$ electrones sobrantes también se colocan lejos. El estado electrónico es el determinante de orbitales disjuntos; no se necesita simetría nuclear. Los centros remotos se eligen a distancias de orden $N^3$ entre sí y de la región central.

El potencial radial $u_a$ tiene constante de Lipschitz a lo sumo $10/a^2$: para $r<a$ se tiene $F_a(r)\le10(r/a)^3$ y $|u_a'(r)|=F_a(r)/r^2$, y fuera vale $u_a(r)=1/r$. Por tanto, cada par de la región central, formado por un electrón interior y un protón exterior, contribuye a $\mathcal U_a$ a lo sumo $(10/a^2)(5b/4)$ por la desigualdad triangular. Los electrones sobrantes aportan como máximo $q u_a(0)$. Así, para todo $a>0$,

$$
\mathcal U_a\le\frac{25kb}{2a^2}+\frac{5q}{2a}
\le \frac{5}{a^2}\left(\frac1{m_p}+\frac1m\right)+\frac{5q}{2a}.
$$

En cambio, la atracción puntual neta de cada par central es al menos $(32/9-32/23)/b$, porque el electrón está a distancia menor que $9b/32$ de $y$ y el protón a más de $23b/32$. Para un $a>0$ común y $N$ suficientemente grande, la contribución remota a $\mathcal M_a$ es cero por el soporte de $w_a$. Al restar la parte suavizada de los pares centrales,

$$
\mathcal M_a\ge
\left(\frac{32}{9}-\frac{32}{23}\right)\frac{k}{b}
-\frac{25kb}{2a^2}\ \longrightarrow\ +\infty .
$$

La cinética central es $O(k^{5/3}/b^2+b^{-2})=O(N)$. Todas las interacciones centrales están acotadas en magnitud por $O(k^2/b+k/b)=O(N^{9/11})$ usando las capas de la cuadrícula para pares de la misma corona y la distancia entre coronas para los demás. Los pares remotos aportan $O(N)$ de cinética e interacción interna y sus interacciones cruzadas son $O(N^2/N^3)$. Esto completa el contraejemplo a la inferencia. Los estados no se reclaman minimizantes; por eso no refutan una cota sobre los fondos espectrales.

**Refuerzo: ni siquiera basta aproximar el fondo por partícula.** En la familia con un núcleo de carga $q$ y el resto de núcleos protones, existen estados cuya energía supera el fondo final en a lo sumo $O(N^{6/11})=o(N)$, satisfacen las cotas de la sonda para todos los radios (con un error aditivo $O(N^{-2})$) y tienen $\mathcal M_a$ divergente para cada radio fijo $a>0$.

Sea $E_N$ el fondo final neutro, con $N$ electrones y $N-q$ protones además de $y$. Para separar un espectador neutro de $L=N-q-k$ protones y $L$ electrones, con fondo $E_{\rm esp}$, compárense los siguientes sistemas **sin forzar su geometría**:

1. Se borra $y$ y se conservan los $N$ electrones. El fondo sube a lo sumo $O(N^{6/11})$ por el [desdoblamiento](carga_alta_desdoblamiento.md).
2. Se borran $k$ protones, todavía con $N$ electrones. El fondo sube a lo sumo $C_p k$ por la [cota de protones en iones](cotas_ionizacion_y_carga.md).
3. Se borran $k+q$ electrones con esos $L$ protones fijos en número, pero móviles. En cada paso con $n$ electrones, $n\ge L$, se tiene $I\le3|E(n,L)|/n\le3b_{\rm H}$: se combinan la regla de suma y la estabilidad $|E(n,L)|\le b_{\rm H}n^{1/3}L^{2/3}$ de la misma nota. El coste total es $O(k+q)$.

Así $0\le E_{\rm esp}-E_N=O(N^{6/11}+k)$ a $q$ fijo. Repítase el empaquetado central anterior con radio $b=N^{-18/121}$ y $k=\lfloor c/b\rfloor$. Manténganse los $q$ electrones sobrantes en paquetes remotos, pero sustitúyanse **todos** los demás pares remotos por una prueba compactamente soportada del espectador neutro, de energía a lo sumo $E_{\rm esp}+1$. Puede tomarse virializada, con cinética $O(N)$ por estabilidad. Para cada $N$, trasládese su soporte lo bastante lejos para que cada partícula del espectador esté a distancia al menos $N^3$ de la región central y de los paquetes sobrantes. La antisimetrización conserva la energía esperada antes de imponer simetría, porque las asignaciones electrónicas a las tres regiones tienen soportes disjuntos. Las interacciones cruzadas son $O(N^{-1})$ y la energía central es a lo sumo $O(b^{-11/3})=O(N^{6/11})$. Por el variacional, la energía de la prueba está entre $E_N$ y $E_N+O(N^{6/11})$.

Para la sonda, $0\le u_a(r)\le1/r$ para **todo** $a$, por lo que la contribución absoluta del espectador a $\mathcal U_a$ es $O(N^{-2})$ independientemente del radio. Esto conserva la desigualdad de la sonda obtenida antes, con ese error adicional. Para cada $a$ fijo, los espectadores ya no contribuyen a $\mathcal M_a$ para $N$ grande, y el término central mantiene la cota inferior de orden $k/b\asymp N^{36/121}$. Así la energía por partícula, incluso junto con estimaciones a todos los radios de la sonda, no sustituye a la optimalidad con error absoluto pequeño. Este refuerzo tampoco es un contraejemplo a la cota sobre los fondos.

**Refuerzo distinto: ni el virial exacto ni la optimalidad frente a traslaciones de $y$ bastan.** Para los mismos ingredientes se pueden realizar simultáneamente las cotas de la sonda, $2T+\langle V\rangle=0$, y

$$
\operatorname{Tr}(H\rho)\le\operatorname{Tr}(H\tau_h\rho\tau_h^*)\qquad(h\in\mathbb R^3),
$$

donde $\tau_h$ traslada solo la coordenada $y$ y $\rho$ es un estado mixto admisible. Aun así $\mathcal M_a[\rho]\to+\infty$ para cada $a>0$ fijo. La optimalidad que se comprueba es frente a traslaciones rígidas, no frente a todas las variaciones de la función de onda.

**Prueba.** Tómense $b=N^{-18/121}$ y $k=\lfloor c/b\rfloor$, ahora con $0<c<(1/5)(m_p^{-1}+m^{-1})$. En el primer empaquetado de esta sección, promediar las rotaciones del estado de las partículas de las dos coronas centrales deja sus respectivas densidades radiales, preserva los soportes y no cambia las estimaciones de energía interna. Manténgase $y$ independiente, con soporte en $|y|<b/32$. Los $q$ electrones sobrantes se colocan en orbitales radiales de coronas remotas disjuntas, de radios y anchuras comparables a $N^3$; los $L=N-q-k$ pares neutros idénticos, en bolas remotas por fuera de esas coronas, disjuntas entre sí y a distancia al menos $N^3$ de ellas. Para cada rotación se antisimetrizan los electrones como antes; las asignaciones a las regiones tienen soportes disjuntos. El promedio define $\rho$ y todas las estimaciones se aplican por linealidad.

Visto por $y$, cada par remoto cancela exactamente en el potencial medio a cualquier posición, porque sus densidades coinciden. Sea $F(r)$ el número medio de electrones menos protones encerrados en la esfera de radio $r$, contando solo las dos coronas centrales y las de electrones sobrantes. Entonces $F(r)\ge0$: se acumulan primero $k$ electrones, después $k$ protones y finalmente $q$ electrones. Por Newton, la atracción neta puntual $U(r)$ satisface $U'(r)=-F(r)/r^2$ y es constante para $r<b/8$. Toda la masa de $y$ está en esa meseta máxima. Trasladar $y$ no cambia ninguna cinética ni otra interacción, y su contribución $-q\langle U\rangle$ no puede disminuir. La misma propiedad se conserva al dilatar globalmente.

Para imponer el virial, denótense por $t>0$ y $v<0$ la cinética y la interacción interna de cada par remoto. Una dilatación común de su orbital compacto permite elegir $2t=-v$. Entre pares distintos, y entre cada par y todas las demás partículas, las interacciones medias son exactamente cero por cancelación de densidades; la interacción **interna** de cada par no se cancela. La cinética y el valor absoluto de la interacción de lo que queda son $O(N^{6/11})$ por las estimaciones de empaquetado y la separación remota. Antes de dilatar, por tanto, $T=Lt+O(N^{6/11})$ y $\langle V\rangle=-2Lt+O(N^{6/11})$. La transformación $x\mapsto\lambda x$ de todas las coordenadas con $\lambda=2T/(-\langle V\rangle)=1+O(N^{-5/11})$ da el virial exacto. Tras ella, el mismo cálculo de la sonda vale con $b'=\lambda b$ y el mismo $k$: $kb'\le\lambda c<(2/5)(m_p^{-1}+m^{-1})$ para $N$ grande. También subsiste la cota inferior divergente para $\mathcal M_a$, con $b'$ en lugar de $b$. Este ejemplo no se reclama cercano al fondo y no cierra la proposición espectral.

## 6. Criterio exacto por interpolación: basta el control integrado

Fijemos $a>0$ y la masa finita $m$ del núcleo insertado. En el mismo espacio con $y$ móvil, sea $H(t)$ el Hamiltoniano que usa el perfil $u_a+t w_a$ para ese núcleo y deja intactas las demás interacciones. Escribamos $e(t)=\inf\sigma H(t)$, de modo que $e(1)=E_q(m)$. En el extremo suave se tiene

$$
E_{q,a}^{\rm suave}\le e(0)\le E_-.
$$

La primera desigualdad se obtiene descartando la cinética de $y$ y trasladando cada sección en $y$ al origen. Para la segunda basta disociar el núcleo suave y el precursor mediante paquetes compactos separados, con cinética de $y$ arbitrariamente pequeña. Así, por (1), $0\le E_--e(0)\le C(a,q)$ uniformemente. Por tanto, controlar por arriba $e(0)-e(1)$ equivale a controlar la ganancia de inserción.

El término de forma que cambia es exactamente $H(t)=H(0)-tq\mathcal M_a$, con $\mathcal M_a$ entendido aquí como operador de multiplicación con los signos de §3. El ínfimo de funciones afines hace cóncava a $e(t)$. Para cada sistema finito, $e(t)$ es finito incluso en un intervalo abierto que contiene $[0,1]$: $u_a$ es acotado y cada término coulombiano es infinitesimalmente acotado en forma respecto a la cinética, también para los coeficientes con signo invertido. Por ello $e$ es Lipschitz en $[0,1]$ **por sistema**, no necesariamente de manera uniforme.

En cualquier $t$ diferenciable, para **toda** sucesión de pruebas $\Psi_\varepsilon$ con energía a lo sumo $e(t)+\varepsilon$ se tiene

$$
\lim_{\varepsilon\downarrow0}q\mathcal M_a[\Psi_\varepsilon]=-e'(t).
$$

En efecto, para $h>0$, ensayar $\Psi_\varepsilon$ en $H(t-h)$ y en $H(t+h)$ da

$$
\frac{e(t-h)-e(t)-\varepsilon}{h}
\le q\mathcal M_a[\Psi_\varepsilon]
\le \frac{e(t)-e(t+h)+\varepsilon}{h}.
$$

Primero se hace tender $\varepsilon$ a cero con $h$ fijo y después $h$ a cero. No se requiere un estado ligado ni se diferencian autoestados. En particular,

$$
e(0)-e(1)=\int_0^1 -e'(t)\,dt .
$$

La parte negativa de esta integral está controlada. Como $e$ es cóncava, su subida total antes de comenzar a bajar es $\max_{[0,1]} e-e(0)$, y $e(t)\le E_-$ en todo $[0,1]$ por la misma prueba de disociación. Si $f_+=\max\{f,0\}$, esto da el criterio equivalente

$$
0\le \int_0^1(-e'(t))_+\,dt
\le E_- - E_q(m),\qquad
E_--E_q(m)\le C(a,q)+\int_0^1(-e'(t))_+\,dt .
$$

De hecho, la integral de la parte positiva es $\max_{[0,1]} e-e(1)$. Basta entonces una cota uniforme **integrada** para la parte positiva del momento en las sucesiones minimizantes de los Hamiltonianos intermedios. No hace falta una cota uniforme para el momento en el extremo puntual $t=1$. Tampoco basta controlar cada intervalo $[0,1-\delta]$ separadamente sin una estimación de la cola: el ejemplo abstracto $e_n(t)=-n t^n$ en $[0,1]$ tiene derivadas uniformemente acotadas en cada uno de esos intervalos y caídas totales iguales a $n$. A la inversa, $e_n(t)=-t^n$ exhibe caídas uniformes con pendientes finales divergentes. Estos ejemplos refutan solo inferencias por concavidad, no afirmaciones sobre fondos coulombianos.

## 7. Fuente fija y núcleo móvil: el término exacto de retroceso

Sea $H_{\rm fijo}=T+V$ el Hamiltoniano con fuente puntual fija en el origen, que conserva el movimiento de todas las partículas originales. Denotemos sus masas por $\mu_i$, su masa total por $M=\sum_i\mu_i$ y su momento total por $P=\sum_i p_i$. Al añadir la cinética de la fuente, de masa $m$, la identidad exacta para el fondo móvil es

$$
E_q(m)=\inf\sigma\!\left(H_{\rm fijo}+\frac{P^2}{2m}\right).
$$

En efecto, se cambian las coordenadas originales $x_i$ por $r_i=x_i-y$ y se transforma Fourier en $y$. La fibra de momento total $K$ tiene operador $H_{\rm fijo}+(K-P)^2/(2m)$. La conjugación por la fase $\exp(i K\cdot\sum_i\mu_i r_i/(M+m))$ sustituye $p_i$ por $p_i+\mu_i K/(M+m)$ en esa fibra. Los términos lineales en $K$ se cancelan y queda $H_{\rm fijo}+P^2/(2m)+|K|^2/(2(M+m))$. La transformación y la fase conservan la antisimetría electrónica. El mínimo de los fondos de fibra es por tanto el fondo de la fibra $K=0$, sin exigir un autovalor.

Como $P^2\le 2MT$ en el sentido de formas, se obtiene una cota explícita, uniforme para cada $M$ dado:

$$
0\le E_q(m)-E_{q,0}^{\rm fijo}
\le \frac{M}{M+m}\big|E_{q,0}^{\rm fijo}\big|.
$$

Para la desigualdad superior, el operador interno es a lo sumo $(1+M/m)T+V$. Por homogeneidad coulombiana, $sT+V$ tiene fondo $E_{q,0}^{\rm fijo}/s$: basta dilatar todas las coordenadas en torno al origen por el factor $s$. El fondo fijo es no positivo por disociación. Esta cota prueba la convergencia por sistema de §2, pero en productos neutros de masas acotadas solo da error $O(N^2/m)$ cuando $m$ es grande respecto a $N$. No justifica intercambiar el límite de masa con el de tamaño.

La identidad también muestra exactamente qué bastaría para transferir una eventual cota uniforme de la masa fija $m$ al caso de fuente inmóvil. Para cada sistema habría que encontrar pruebas normalizadas de $H_{\rm fijo}$ con error absoluto de energía $O(1)$ y $\langle P^2\rangle=O(1)$, uniformes en el tamaño. Esta condición equivale a que el error de retroceso $E_q(m)-E_{q,0}^{\rm fijo}$ sea $O(1)$: la suficiencia es variacional y, para la necesidad, en una prueba a error $\varepsilon$ de la fibra $K=0$, tanto $\langle H_{\rm fijo}\rangle-E_{q,0}^{\rm fijo}$ como $\langle P^2\rangle/(2m)$ son no negativos y su suma es a lo sumo el error de retroceso más $\varepsilon$. La estimación extensiva de la cinética no demuestra esa condición.

## 8. Estado final de la investigación

**Único problema sin resolver: carga puntual $q=2$ en un precursor de hidrógeno arbitrario.** No se ha demostrado ni refutado una cota $O(1)$. La cota incondicional obtenida es $O(L^{6/11})$ con $L$ núcleos. Para la versión móvil basta estudiar productos neutros con enlace interno, por la [reducción espectral](fragmentacion_y_enlace.md). Los ejemplos de §§3, 5 y 6 descartan inferencias a partir de cotas extensivas, sondas, traslaciones rígidas o concavidad por sí solas; §7 no permite suplir la estimación faltante tomando la masa al infinito. Para reabrir la búsqueda hace falta una estimación nueva de la contribución integrada cerca de $t=1$ en §6 o una familia cuyos **fondos espectrales** presenten una diferencia divergente. No se cuenta el problema como cerrado ni se usa la cota conjetural en ningún resultado demostrado.

**Fuera de la cola activa, sin afirmar que estén resueltos:** certificar cotas estrechas para moléculas concretas; extender la simetría nuclear a especies diluidas sin usar el intercambio inválido; establecer prioridad bibliográfica; formular un límite de defecto con una secuencia física especificada. Ninguno de estos objetivos pendientes se utiliza como premisa de los teoremas comprobados.
