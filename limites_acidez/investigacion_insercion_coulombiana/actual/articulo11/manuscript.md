# Una cota local para la inserción de carga dos

**Cota local y comparación por exceso electrónico real**

**Alfonso Villar García**  
Investigador independiente, Santiago de Compostela, A Coruña, España

## Resumen

Se propone una demostración de una cota uniforme para la ganancia de energía al insertar una fuente puntual fija de carga \(+2\) en hidrógeno móvil. El precursor contiene \(M\) protones móviles etiquetados y \(N=M+2\) electrones de espín \(\tfrac12\), antisimétricos en posición y espín. La fuente se inserta sin cambiar el número de electrones, y ambos sistemas se comparan mediante sus ínfimos espectrales relajados. La estrategia atenúa suavemente la distribución de carga móvil, descompone el núcleo de Coulomb en una parte regular y otra de Yukawa, y usa una comparación fermiónica de dos canales para probar ambos signos del campo local. Una localización escalar del potencial y una absorción de términos dan cotas uniformes de momentos locales; estas cotas implican el criterio de momento compacto que basta para controlar la ganancia de inserción. El apéndice desarrolla la construcción de Fock, el control del coste cinético, la densidad exacta en media de los electrones auxiliares y la comparación de los ínfimos mediante borrado y restauración de partículas. El resultado se presenta como una demostración propuesta, pendiente de revisión externa; no se atribuye a los manuscritos previos.

**Palabras clave:** sistemas de Coulomb; inserción nuclear; carga dos; estabilidad a corto alcance; desigualdad de Lieb–Thirring

**Nota de versión:** revisión 2, 21 de diciembre de 2026. La corrección central del apéndice A cuenta los huecos del subespacio auxiliar en cada sector de salida; no asigna procedencia a electrones indistinguibles ni supone una ley binomial.

## 1. Resultado propuesto

Para cada cota inferior fija \(m_p>0\) de las masas protónicas, se propone demostrar que existe \(C(m_p)<\infty\), independiente del número de protones y de sus masas individuales, tal que

$$
0\le D(M)-B(M)\le C(m_p).
\tag{1}
$$

La idea es pagar las fluctuaciones del potencial mediante una comparación variacional. Si el potencial suavizado observado en una región es muy positivo, se añaden electrones; si es muy negativo, se añaden protones. La cantidad de partículas auxiliares se escoge proporcional al tamaño de la fluctuación. La ganancia es cuadrática en esa fluctuación, mientras que el coste cinético de Pauli de los electrones auxiliares crece como \(k^{5/3}\). La comparación requiere imponer correctamente la antisimetría electrónica completa; no basta con multiplicar la función de onda original por orbitales auxiliares sin construir un estado fermiónico.

La propuesta evita restaurar las partículas retiradas en sus posiciones originales. En su lugar, atenúa ligeramente la población con una función espacial suave y la mezcla con un segundo sistema fermiónico. Una localización previa por el valor de un potencial suavizado permite escoger el signo y el número de cargas entrantes sin construir orbitales que dependan de todas las coordenadas del estado original.

Hay dos dificultades. La atenuación no uniforme deja un término de segundo orden en el campo; se controla con una estimación de energía ponderada. Una localización espacial brusca destruiría la compensación de cargas; se evita con pesos suaves y una identidad de conmutador para el núcleo de Yukawa. El argumento no supone la condición sectorial ni una cavidad vacía, y no exige separación microscópica de partículas.

El resultado es una propuesta de demostración, no una afirmación de revisión externa ni de prioridad. Las ecuaciones y apéndices forman parte de la prueba propuesta.

## 2. Modelo y notación

Se trabaja en unidades atómicas y en el dominio de forma \(H^1\). Hay \(M\) protones móviles etiquetados, de masas \(m_j\ge m_p>0\), y \(N=M+2\) electrones de masa uno y espín \(\tfrac12\). La función de onda es antisimétrica en las variables electrónicas completas. La fuente de carga \(+2\) permanece fija en el origen. No se impone simetría de permutación sobre los protones. Escribimos \(v(x)=|x|^{-1}\) y

$$
H_0=T+\sum_{i<j}z_i z_jv(x_i-x_j),
\qquad
H_2=H_0+2\sum_i z_i v(x_i),
\tag{2}
$$

donde \(z_i=+1\) para protones y \(z_i=-1\) para electrones; \(T\) suma las formas cinéticas \(-\Delta_i/(2m_i)\). Sean

$$
D(M)=\inf\sigma(H_0),\qquad B(M)=\inf\sigma(H_2).
\tag{3}
$$

Los ínfimos pueden ser umbrales de disociación y no se supone que sean autovalores. Separar la fuente de ensayos compactamente soportados del precursor da \(B(M)\le D(M)\).

Para el argumento se toma un estado normalizado \(\Psi\) con

$$
\varepsilon=\langle H_2\rangle_\Psi-B(M),\qquad 0\le\varepsilon\le1.
\tag{4}
$$

Los corchetes denotan esperanza, incluidos espines y todas las coordenadas móviles. Las constantes positivas \(c,C\) pueden cambiar de una línea a otra y depender de \(m_p\) y de perfiles fijos; las dependencias adicionales se indican explícitamente. Ninguna constante uniforme depende de \(M\), del centro \(b\) o de las masas protónicas concretas.

La conexión con la comparación de fuente suavizada de [3] es la siguiente. Para un paquete radial normalizado de radio \(r\), sea \(u_r=v*|\varphi_r|^2\) y \(w_r=v-u_r\). Por el teorema de Newton, \(w_r\ge0\) y se anula fuera de la bola de radio \(r\). Se define el momento compacto firmado

$$
C_r[\Psi]=
\left\langle\sum_{i\in e}w_r(x_i)-\sum_{j\in p}w_r(R_j)\right\rangle_\Psi.
\tag{5}
$$

Una cota superior uniforme de \(C_r\), para un mismo \(r>0\) en una sucesión minimizante de cada sistema, es suficiente para acotar la ganancia de inserción. La estrategia de este trabajo pretende deducir esa cota, y también una comparación directa, a partir de estimaciones locales.

## 3. Pesos suaves y campos locales

Sea \(b\in\mathbb R^3\) cualquier centro. Primero se fija \(R\ge1\) grande y después \(0<t<1/4\) pequeño. Definimos

$$
g(x)=\left(1+\frac{|x-b|^2}{R^2}\right)^{-4},
\qquad f=tg,\qquad d=\sqrt f,\qquad s=\sqrt{1-f}.
\tag{6}
$$

Se tiene \(|\nabla g|\le Cg/R\), \(|\nabla^2g|\le Cg/R^2\), y en cubos de lado fijo la razón entre el máximo y el mínimo de \(g\) está acotada uniformemente en \(b\) y \(R\). La amplitud de supervivencia de cada partícula es \(s\); para un par de partículas antiguas deja de contarse la fracción

$$
L_{ij}=f_i+f_j-f_if_j.
\tag{7}
$$

La medida puntual de las cargas móviles, sin la fuente, es

$$
\mu=\sum_i z_i\delta_{x_i}.
\tag{8}
$$

Separamos el núcleo de Coulomb en una parte regular y otra de Yukawa, con longitud de cribado uno:

$$
Y(r)=\frac{e^{-r}}r,\qquad K=v-Y,\qquad K(0)=1,
\qquad \phi=K*\mu,\qquad \psi=Y*\mu=-\Delta\phi.
\tag{9}
$$

En sentido distribucional, \(4\pi\mu=(1-\Delta)\psi\). Para cada sistema finito, \(\phi\) es acotada y \(\nabla\phi,\psi\in L^2(\mathbb R^3)\). En efecto, \(\nabla K\) es acotada cerca del origen y \(O(r^{-2})\) en el infinito, mientras que \(Y\in L^2\).

Definimos

$$
F=\int g\bigl(|\nabla\phi|^2+\psi^2\bigr),\qquad
H=\int g\phi^2,
\tag{10}
$$

$$
n=\sum_i g_i,\qquad
P=\sum_{j\in p}\frac{g(R_j)}{\operatorname{dist}_j},
\qquad
T[g]=\sum_i\int g_i\frac{|\nabla_i\Psi|^2}{2m_i}.
\tag{11}
$$

En \(P\), \(\operatorname{dist}_j\) es la distancia del protón \(j\) al protón móvil más cercano distinto de él; si no hay otro protón, se toma su inverso igual a cero. La fuente fija no se cuenta en \(P\). La cantidad principal es

$$
X(b)=T[g]+\langle P+F\rangle,\qquad
X_*=\sup_b X(b),\quad H_*=\sup_b\langle H\rangle,\quad
n_*=\sup_b\langle n\rangle.
\tag{12}
$$

Para cada sistema y estado fijos estos supremos son finitos; esta finitud previa no se usa como cota uniforme.

### 3.1. El conteo es de orden inferior

Para todo \(\delta>0\), la estimación propuesta es

$$
n_*\le\delta X_*+C_{\delta,R}.
\tag{13}
$$

Para los protones, en cada cubo unitario que contiene \(q\ge2\) partículas, subdividir cada arista en \(\lfloor(q/2)^{1/3}\rfloor\) partes deja al menos \(q/2\) etiquetas acompañadas en su subcubo. La suma de inversos de distancias es al menos \(cq^{4/3}\). La comparabilidad local de \(g\) y \(q\le\delta' q^{4/3}+C_{\delta'}\) permiten sumar los cubos y pagar el conteo con un múltiplo arbitrariamente pequeño de \(P\), más una constante.

Para los electrones, se usa un corte igual a uno en cada cubo unitario y soportado en el cubo triple. Lieb–Thirring aplicado a la matriz electrónica localizada controla el momento \(5/3\) del conteo medio mediante la cinética localizada más el conteo medio del cubo triple. La matriz sigue entre cero y uno. Hölder en el cubo, comparabilidad de \(g\), solapamiento finito y Young con coeficiente arbitrario dan (13); la suma de los máximos de \(g\) sobre los cubos es \(O(R^3)\).

## 4. La parte regular del potencial

Para \(W=K\) o \(Y\), sea

$$
Q(W)=\sum_{i<j}L_{ij}z_i z_jW(x_i-x_j).
\tag{14}
$$

Para \(R\) suficientemente grande y \(t\) suficientemente pequeño, con umbrales independientes, se demuestra

$$
Q(K)\ge ctF-Ct\frac{H}{R^2}-Ctn.
\tag{15}
$$

Con

$$
D_K(\nu)=\iint K(x-y)\,d\nu(x)\,d\nu(y),
$$

la expansión exacta, incluida la corrección diagonal, es

$$
Q(K)=t\int g\phi\,d\mu-\frac{t^2}{2}D_K(g\mu)
-\frac12\sum_i(2f_i-f_i^2).
\tag{16}
$$

La última suma es al menos \(-tn\). Para el primer término, integrar la ecuación de \(\phi\) por partes da

$$
4\pi\int g\phi\,d\mu
=F+\int\phi\,\nabla g\cdot\nabla\phi
-\int\psi(2\nabla g\cdot\nabla\phi+\phi\Delta g).
\tag{17}
$$

Por Cauchy–Schwarz y las cotas sobre las derivadas de \(g\), el primer error queda acotado por \(F/8+CH/R^2\); los otros dos cuestan \(CF/R\) y \(F/8+CH/R^4\). Para \(R\) grande se conserva al menos una fracción positiva de \(F\).

El término de segundo orden no se paga con \(H\). Para \(u\) suave y compactamente soportada, definimos

$$
\mathcal E(u)=\int\bigl(|\nabla u|^2+|\Delta u|^2\bigr).
$$

El producto y Hardy centrada en \(b\) implican

$$
\int \frac{|\nabla(gu)|^2+|\Delta(gu)|^2}{g}\le C\mathcal E(u).
\tag{18}
$$

Los términos sin derivadas de \(u\) se controlan mediante \(\int g|u|^2/R^2\) y \(g/R^2\le |x-b|^{-2}\). Probando la ecuación de \(\phi\) con \(gu\),

$$
4\pi\left|\int gu\,d\mu\right|
\le C\sqrt F\sqrt{\mathcal E(u)}.
\tag{19}
$$

Tomando \(u=K*(g\mu)\) se obtiene \(\mathcal E(u)=4\pi D_K(g\mu)\) y \(D_K(g\mu)\le CF\). La elección se justifica aproximando en la norma \(\mathcal E\) mediante truncación en el infinito y regularización; las evaluaciones puntuales son continuas en esa norma porque \((|\xi|^2+|\xi|^4)^{-1}\) es integrable en dimensión tres. Por tanto, para \(t\) pequeño se absorbe el término \(t^2D_K(g\mu)\), y resulta (15).

## 5. Singularidad de Yukawa y signo de las parejas

### 5.1. Identidad de conmutador

Sea \(h=\sqrt{2f-f^2}\). Se tiene

$$
L_{ij}=h_i h_j+\frac12(f_i-f_j)^2+\frac12(h_i-h_j)^2.
\tag{20}
$$

Las dos diferencias cuadradas, ponderadas por \(z_i z_j\), no tienen signo fijo; estimarlas en valor absoluto término a término podría costar el cuadrado del conteo local. Para \(u=f\) o \(u=h\), definimos

$$
J(u)=\sum_{i<j}z_i z_j(u_i-u_j)^2Y_{ij}.
\tag{21}
$$

Con \(A=1-\Delta\), la identidad fundamental es

$$
4\pi J(u)=\int|\nabla u|^2\psi^2-\|[A,u]\psi\|_{-1}^2,
\tag{22}
$$

donde la norma al cuadrado es el emparejamiento con \(A^{-1}\). Para demostrarla, se regulariza \(\mu\) por convolución. Como \(A\psi=4\pi\mu\), el lado de pares regularizado es

$$
\langle u^2\psi,A\psi\rangle-\langle uA\psi,A^{-1}uA\psi\rangle.
$$

Se sustituye \(uA\psi=A(u\psi)-[A,u]\psi\). Por partes,
\(\langle u\psi,[A,u]\psi\rangle=\int|\nabla u|^2\psi^2\), y
\([A,u]\psi=-2\nabla\cdot(\psi\nabla u)+\psi\Delta u\). La dualidad con \(H^1\) da

$$
\|[A,u]\psi\|_{-1}^2
\le C\int\bigl(|\nabla u|^2+|\Delta u|^2\bigr)\psi^2.
\tag{23}
$$

Para \(u=f,h\), \(|\nabla u|+|\Delta u|\le C\sqrt{tg}/R\); de ahí \(J(u)\ge-CtF/R^2\). Al quitar la regularización, \(\psi\) converge en \(L^2\) y el núcleo compensado de pares converge por continuidad.

### 5.2. Representación por solapamiento de bolas

Para las parejas \(h_i h_j\) se usa la representación de Yukawa como mezcla positiva de núcleos de solapamiento de bolas. Si \(\Omega_l(r)\) es el volumen común de dos bolas de diámetro \(l\) separadas por \(r\), entonces

$$
Y(r)=\int_r^\infty\beta(l)\Omega_l(r)\,dl,\qquad
\beta(l)=\frac{2e^{-l}(8+8l+4l^2+l^3)}{\pi l^5},
\tag{24}
$$

donde

$$
\Omega_l(r)=\frac{\pi(2l+r)(l-r)^2}{12}\quad (r<l),
\qquad \Omega_l(r)=0\quad(r\ge l).
$$

En efecto, dos derivadas en \(r\) dan \(\pi r/2\) en \(r<l\), sin términos de borde porque \(\Omega_l\) y su primera derivada se anulan en el contacto. Además, \(\beta(l)=-(2/\pi)(Y''(l)/l)'\); ambas expresiones decaen en el infinito.

En una bola hay \(p\) protones y \(e\) electrones. La suma de pares ponderados es la mitad del cuadrado de la carga ponderada menos la mitad de la suma de \(h_i^2\). Para \(l\le1\), con \(R\) grande, el mayor \(h_i\) en la bola es a lo sumo \(1.1\) veces el menor, por la cota de \(|\nabla\log h|\). La contribución en cada bola satisface

$$
\sum_{i<j}z_i z_jh_ih_j
\ge c\,\mathbf1_{\{p\ge2\}}\sum_{j\in p}h_j^2
-C\,\mathbf1_{\{p\ge1\}}\sum_{i\in e}h_i^2.
\tag{25}
$$

Si \(p\ge2\) y \(e\le p/10\), dos veces la suma, dividida por el mínimo \(h^2\), es al menos \((0.89p)^2-1.21\cdot1.1p\), que domina un múltiplo positivo de \(p\). Si \(e>p/10\) y \(p\ge1\), se descarta el cuadrado y se paga con el conteo electrónico, aumentando \(C\). Los casos \(p=0\) y \((p,e)=(1,0)\) son inmediatos. Para \(l>1\) basta \(-\tfrac12\sum_i h_i^2\), cuyo coste integrado es \(O(tn)\) por el decaimiento de \(\beta\).

Se integra sobre los centros de las bolas y luego sobre \(l\) con peso \(\beta\). Si un protón tiene un vecino a distancia \(a\le1/4\), los centros que contienen el par ocupan volumen al menos \(cl^3\) cuando \(2a\le l\le4a\), y \(\beta(l)\ge cl^{-5}\) ahí. El pago por etiqueta es al menos \(h_j^2/a\). Las parejas mutuas pueden contar para ambas etiquetas, ya que el término local suma sobre protones. Para \(a>1/4\) el coste se absorbe en \(Ctn\). Para un electrón a distancia \(\rho\) del protón más cercano, los centros desfavorables exigen \(l\ge\rho\), tienen volumen a lo sumo \(Cl^3\), y \(\beta(l)\le Cl^{-5}\). Su coste es a lo sumo \(Ch_i^2/\rho\); si no hay protones se toma \(1/\rho=0\). Usando \(tg\le h^2\le2tg\) y (22) se obtiene

$$
Q(Y)\ge ctP-Ct\left(n+\frac{F}{R^2}
+\sum_{i\in e}\frac{g_i}{\rho_i}\right).
\tag{26}
$$

### 5.3. Absorción de las singularidades electrónicas

Se añade el cambio de la fuente \(2t\int gv\,d\mu\); su parte protónica tiene signo favorable. Para la parte electrónica basta la distancia al centro positivo más cercano, incluida la fuente. Para cualquier \(\alpha>0\),

$$
\left\langle\sum_{i\in e}
\frac{g_i}{\operatorname{dist}_+(x_i)}\right\rangle
\le\alpha T[g]+C_\alpha(1+\langle n\rangle).
\tag{27}
$$

Se fijan las coordenadas protónicas y se aplica Lieb–Thirring a la matriz electrónica condicional, localizada por cortes iguales a uno en cada cubo unidad y nulos fuera del cubo triple. Para \(W=(1/\operatorname{dist}_+-1)_+\), la integral local de \(W^{5/2}\) se acota por una constante por centro positivo a distancia a lo sumo uno, sumando integrales de \((v-1)_+^{5/2}\). Hölder y Young pagan el potencial con una fracción arbitraria de la cinética localizada y el conteo del cubo. Se multiplica por el máximo local de \(g\) y se suma; los cortes triples tienen solapamiento acotado y cada centro paga a lo sumo una constante por su propio peso. La fuente paga una constante. Integrar las fibras da (27), también para estados correlacionados.

Combinando (15), (26) y (27), eligiendo \(\alpha\) pequeño y \(R\) grande para absorber \(F/R^2\), resulta

$$
T[g]+t^{-1}\langle Q(v)\rangle
+2\left\langle\int gv\,d\mu\right\rangle
\ge cX(b)-C\left(1+\langle n\rangle+\frac{\langle H\rangle}{R^2}\right),
\tag{28}
$$

donde \(Q(v)=Q(K)+Q(Y)\).

## 6. Comparación variacional para los dos signos

### 6.1. Campo suavizado y localización escalar

Sea \(q\) el producto trasladado al cubo unidad centrado en \(b\) de tres densidades unidimensionales, cada una cuadrado normalizado de una función suave no negativa y compactamente soportada en \((-1/2,1/2)\). Definimos

$$
 \eta=\frac{gq}{\int gq},\qquad V=v*\eta,\qquad
D_\eta=\int\eta V,\qquad
B_b=2V(0)+\int(1-tg)V\,d\mu.
\tag{29}
$$

\(B_b\) es una variable de configuración, no la energía \(B(M)\). La fuente aporta \(2V(0)\). Por suavidad, \(|V(x)|\le C/(1+|x-b|)\), \(|\nabla V(x)|\le C/(1+|x-b|)^2\), y \(|\nabla g|\le C/(1+|x-b|)\).
En el cubo \(g\ge c>0\); por tanto, \(\eta\), sus dos primeras derivadas, \(\|\nabla\sqrt\eta\|_2\) y \(D_\eta\) están uniformemente acotados para \(R\ge1\). También se tienen las cotas indicadas para \(V\) por integración local y decaimiento en el exterior.

Se toma una partición suave por cuadrados \(\chi_l^2\) de la recta, indexada por \(l\in\mathbb Z\), con soporte \(|u-l|\le1\). Puede obtenerse trasladando un corte positivo en \([-\tfrac12,\tfrac12]\), soportado en \((-1,1)\), y normalizando por la raíz de la suma de cuadrados. Sean \(\Psi_l=\chi_l(B_b)\Psi\). Cada rama conserva la antisimetría y para un sistema finito solo hay un número finito de ramas no nulas. La fórmula IMS da el coste

$$
I\le C\left\langle\sum_i(1+|x_i-b|)^{-4}\right\rangle
\le Cn_*.
\tag{30}
$$

La primera desigualdad se obtiene derivando \(B_b\) respecto de una coordenada a la vez y usando que \(\sum_l|\chi_l'|^2\) está acotada. La segunda se obtiene con cubos unidad: el conteo medio en cada cubo está acotado por \(Cn_*\), y los máximos del peso de exponente cuatro son sumables.

### 6.2. Lema de dos canales

En cada rama normalizada se aplica el lema del Apéndice A. Para todo \(k\ge0\) y \(\sigma=\pm1\), existe una salida mixta de energía media \(E'\) con

$$
B(M)-Ck\le E',
\tag{31}
$$

$$
E'\le K_s+\langle U_a\rangle_l+\sigma k\langle B_b\rangle_l
+\frac{k^2D_\eta}{2}+Ct^{-2/3}k^{5/3}.
\tag{32}
$$

\(U_a\) es el potencial original con cada carga móvil \(z_i\) sustituida por \(a_i z_i\), donde \(a_i=1-tg_i\), y sin modificar la fuente. \(K_s\) suma las energías de \(\nabla_i(s_i\Psi_l)\) en la rama normalizada. Los pares nuevos y el cambio de número de partículas están incluidos en el lado derecho. \(D_\eta=\int\eta V\) es el coste de Coulomb cuadrático; el coeficiente \(D_\eta/2\) no depende de \(t,b,R\). La cota inferior \(B(M)-Ck\), también uniforme en \(t\), se demuestra en A.4–A.5 contando el exceso electrónico de cada sector mediante los huecos del canal descartado.

Elegimos \(\sigma\) opuesto al signo de \(l\) y

$$
k=\left\lfloor\frac{|l|}{1+D_\eta}\right\rfloor,
\tag{33}
$$

y \(k=0\) si \(l=0\). En el soporte de la rama, \(\sigma kB_b\le-k|l|+k\), salvo el error de redondeo de orden lineal. La combinación del término lineal y \(D_\eta k^2/2\) deja una contribución cuadrática negativa: el coeficiente de \(l^2\) es \(-(2+D_\eta)/(2(1+D_\eta)^2)\). Como \(5/3<2\), Young absorbe \(Ct^{-2/3}|l|^{5/3}\le\lambda l^2+C_\lambda t^{-4}\). Se obtiene \(-c\langle B_b^2\rangle_l+C(1+t^{-4})\), con \(c>0\) independiente de \(t\). No se reemplaza una media del cuadrado por el cuadrado de una media; se usa \(|B_b-l|\le1\) en cada rama.

### 6.3. Suma de ramas

Se multiplican las desigualdades por las normas al cuadrado y se suman. Los términos de potencial reconstruyen exactamente el estado original. Para la cinética,

$$
K_s(\Psi)=T-tT[g]
+\sum_i\left\langle
\frac{|\nabla s_i|^2+t\Delta_i g/2}{2m_i}
\right\rangle.
\tag{34}
$$

El último término, en valor absoluto, es a lo sumo \(Ct\langle n\rangle/R^2\). La pérdida de potencial antiguo es \(Q(v)+2t\int gv\,d\mu\). Trasladando esas pérdidas al otro lado, aplicando (28), usando \(\varepsilon\le1\) y el control IMS, se obtiene

$$
ctX(b)+c'\langle B_b^2\rangle
\le Ct\frac{\langle H\rangle}{R^2}+Cn_*+C(1+t^{-4}).
\tag{35}
$$

Los coeficientes \(c,c'>0\) son uniformes para \(R\) suficientemente grande y \(t\) suficientemente pequeño. La construcción fermiónica y el coste espectral que hacen válido (31)–(32) se detallan en el Apéndice A.

## 7. Absorción y control del momento compacto

### 7.1. El potencial medio controla la constante local

Escribimos

$$
Z_*=\sup_b\langle B_b^2\rangle,\qquad
A_b=\int V\,d\mu.
$$

Por la ecuación de \(\phi\), o usando \(v=K+Y\),

$$
A_b=\int(\eta-\Delta\eta)\phi.
\tag{36}
$$

El peso \(\eta-\Delta\eta\) está en el cubo unidad centrado en \(b\), tiene masa uno y norma \(L^2\) fija. Restar la media de \(\phi\) en el cubo y aplicar Poincaré y Cauchy da, para cada cubo unidad \(Q\) de centro \(y\),

$$
\int_Q\phi^2\le C\left(A_y^2+\int_Q|\nabla\phi|^2\right).
\tag{37}
$$

La estimación dual (19), aplicada a \(V\), implica \(|\int gV\,d\mu|^2\le CF\), pues \(\mathcal E(V)\) es finita e invariante por traslaciones. Además, \(V(0)\) está acotada uniformemente. Por tanto,

$$
\sup_b\langle A_b^2\rangle\le C(1+Z_*+t^2X_*).
\tag{38}
$$

Para un centro fijo \(b\), se multiplica (37) por el máximo de \(g\) en cada cubo. Las integrales del gradiente suman a lo sumo \(CF\), por comparabilidad local de \(g\); las medias cuadráticas cuestan a lo sumo \(CR^3\) veces su supremo. Así,

$$
H_*\le CX_*+CR^3(1+Z_*+t^2X_*).
\tag{39}
$$

### 7.2. Orden de elección de constantes

Los términos de la izquierda en (35) son no negativos. Tomando supremos por separado, con pérdida a lo sumo de un factor dos, dividiendo por \(t\) y sustituyendo (39), queda

$$
X_*+\frac{Z_*}{t}
\le C(R^{-2}+Rt^2)X_*+CRZ_*
+C\frac{n_*}{t}+C_R(1+t^{-4}).
\tag{40}
$$

La constante \(C\) sin subíndices no crece con \(R\) ni con \(1/t\). Se fija primero \(R\) grande para que \(C/R^2\le1/4\) y se cumplan las condiciones anteriores. Luego se fija \(t\) pequeño para que \(CRt^2\le1/4\), \(CRt\le1/2\), y para que valgan las estimaciones de las secciones 4 y 5. Finalmente se aplica (13) con \(\delta\) tan pequeño que \(C\delta/t\le1/4\). Se absorben todos los coeficientes variables y quedan acotados \(X_*,Z_*,n_*,H_*\) por constantes comunes a todos los sistemas y estados con exceso de energía a lo sumo uno.

No se toma un límite en el tamaño del sistema ni se exige simultaneidad en una familia infinita de estados minimizantes. Para cada estado y tamaño fijos, los supremos son finitos antes de la absorción. Los factores \(C_R(1+t^{-4})\), aunque puedan ser grandes, son constantes fijas una vez elegido el orden de parámetros.

### 7.3. Consecuencia para el momento compacto

Con \(b=0\), un corte igual a uno en la bola unidad y soportado en la bola de radio dos cuesta una constante en cinética electrónica localizada, por \(X_*,n_*\). Hardy aplicado a cada coordenada con ese corte y Cauchy–Schwarz en la suma dan

$$
\left\langle\sum_{i\in e}
\frac{\mathbf1_{\{|x_i|\le1\}}}{|x_i|}\right\rangle
\le C\sqrt{n_*(X_*+n_*)}\le C.
\tag{41}
$$

Para el paquete radial de radio uno de (5), \(0\le w_1\le v\), y \(w_1\) se anula fuera de la bola unidad. La contribución protónica a \(C_1\) tiene signo favorable. Por tanto, (41) da una cota común para \(C_1\) en cualquier sucesión minimizante una vez que su exceso sea a lo sumo uno. Esto establece el criterio suficiente (5) para la ganancia de inserción.

### 7.4. Comparación directa con la fuente fija

La parte suave en el origen también queda acotada en media. En la bola de radio dos, las esperanzas de las integrales de \(\phi^2\), \(|\nabla\phi|^2\) y \(|\Delta\phi|^2\) se controlan con \(H_*,X_*\). Multiplicar \(\phi\) por el corte anterior y usar \(\|\nabla^2u\|_2=\|\Delta u\|_2\), seguida de \(H^2(\mathbb R^3)\hookrightarrow L^\infty(\mathbb R^3)\), da

$$
\langle|\phi(0)|^2\rangle\le C.
\tag{42}
$$

El representante continuo coincide con \(K*\mu\). En el término de Yukawa, la parte electrónica interior se controla mediante (41); en el exterior, la suma sobre cubos converge por el decaimiento exponencial y el control \(n_*\) del conteo local. Los protones en \(Y\) contribuyen con signo favorable. En consecuencia,

$$
\left\langle\int v\,d\mu\right\rangle
=\langle\phi(0)+\int Y\,d\mu\rangle\ge-C.
\tag{43}
$$

Eliminar la fuente en el mismo estado da

$$
D(M)\le B(M)+\varepsilon-2\left\langle\int v\,d\mu\right\rangle.
\tag{44}
$$

Se hace \(\varepsilon\to0\) a tamaño y masas fijos para obtener la cota uniforme superior. La desigualdad \(D(M)\ge B(M)\) ya se sigue por separación de ensayos compactos. Para una fuente móvil de masa positiva, descartar su cinética y trasladar las fibras a su origen acota su ínfimo por abajo por \(B(M)\); la cota superior de la ganancia se conserva. La no negatividad móvil se obtiene separando un paquete de fuente con energía cinética tendiendo a cero.

## 8. Alcance y estado de la propuesta

La demostración propuesta usa protones móviles etiquetados y una cota inferior común \(m_j\ge m_p\). No cubre geometrías nucleares prescritas ni calcula la constante óptima. No necesita la hipótesis sectorial de [3]. La construcción de dos canales del apéndice es parte de la prueba y no una hipótesis adicional.

El argumento es nuevo respecto de los resultados invocados: su paso central es la comparación adaptativa con partículas auxiliares de ambos signos, después de atenuar la distribución original. La prueba incluye el coste de Pauli, las correcciones diagonales y el borrado/restauración de etiquetas para comparar los ínfimos. El texto se ofrece como demostración propuesta y está pendiente de revisión externa; las afirmaciones no se presentan como resultados revisados por pares ni se atribuyen a los manuscritos citados.

## Apéndice A. Construcción del ensayo y coste espectral

### A.1. Lema de dos canales de Fock

Sea \(\Psi\) un estado \(H^1\) normalizado del sistema con fuente \(+2\), \(M\) protones y \(N=M+2\) electrones. Fijemos \(b\), \(R>0\), \(0<t<1/4\) y un entero \(k\ge0\). Sea \(\eta\) la densidad de la Sección 6, trasladada al cubo unidad centrado en \(b\), con raíz suave y soporte compacto. Ponemos \(V=v*\eta\) y \(D_\eta=\int\eta V\). Para una carga entrante \(\sigma=-1\) (electrón) o \(\sigma=+1\) (protón), la construcción da una salida mixta de energía media \(E'\) tal que

$$
B(M)-Ck\le E',
\tag{45}
$$

$$
E'\le K_s+\langle U_a\rangle+\sigma kF_b+\frac{k^2D_\eta}{2}
+Ct^{-2/3}k^{5/3},
\tag{46}
$$

$$
F_b=2V(0)+\left\langle\int aV\,d\mu\right\rangle,\qquad a=1-tg.
\tag{47}
$$

\(U_a\) es el potencial original con cada carga móvil reemplazada por \(a(x_i)z_i\), sin modificar la fuente. \(K_s\) suma \(\|\nabla_i(s(x_i)\Psi)\|_2^2/(2m_i)\) sobre las partículas móviles. La constante \(C\) del coste espectral inferior y del coste cinético superior es independiente de \(t,R,b,k,M\) y de las masas \(m_j\ge m_p\); depende de \(m_p\) y de los perfiles fijos. \(D_\eta=\int\eta V\) es uniformemente acotado para los perfiles de la Sección 6.

### A.2. Canales electrónicos y antisimetría

Para cada protón se usan las ramas \(s\) (conservar) y \(d\) (trazar), sumando sin renormalizar. Para los electrones se toman dos copias ortogonales del espacio de una partícula, que incluye posición y espín. En la primera se coloca el estado original, posiblemente entrelazado con los protones; en la segunda, un determinante auxiliar independiente de \(n\) orbitales, o el vacío. Se aplica la rotación puntual

$$
\begin{pmatrix}s&d\\-d&s\end{pmatrix}
\tag{48}
$$

y su potencia exterior, y después se traza el segundo canal. La rotación es unitaria en cada sector total: el estado resultante es fermiónico y da una mezcla en espacios antisimétricos físicos, no un producto de electrones distinguibles.

El campo de salida es \(c(X)=s(x)e(X)+d(x)h(X)\), con \(X\) incluyendo espín. Las relaciones canónicas de anticonmutación se conservan porque \(s^2+d^2=1\) y los canales distintos anticonmutan. Como cada entrada tiene número fijo, en cada canal coinciden creaciones y aniquilaciones. Si \(\gamma\) es la matriz electrónica reducida original, \(\operatorname{Tr}\gamma=N\), y \(P\) es el proyector auxiliar de rango \(n\), las matrices de salida son

$$
\gamma_1=s\gamma s+dPd=:A+L,\qquad
\gamma_2=d\gamma d+sPs.
\tag{49}
$$

En particular, \(0\le\gamma_j\le1\), y para la primera salida

$$
0\le A+L\le1.
$$

En efecto, para todo orbital de prueba \(u\), el número esperado es \(\langle su,\gamma su\rangle+\langle du,Pdu\rangle\le\|su\|^2+\|du\|^2=\|u\|^2\). Esta comprobación de una partícula no reemplaza la construcción exterior necesaria para calcular el término de dos cuerpos.

En \(c^\dagger(X)c^\dagger(Y)c(Y)c(X)\), el término de cuatro campos antiguos conserva la densidad original de pares ordenados y adquiere el factor \(a(x)a(y)\). Los protones antiguos llevan el mismo peso. Para una pareja electrón–protón, la expansión de \(c^\dagger c\) con el observable protónico conserva la correlación original: la parte antigua lleva los dos factores \(a\), y la auxiliar se promedia de forma independiente solo en el canal nuevo. Un par con la fuente lleva un único factor \(a\). De este modo se obtiene \(\langle U_a\rangle\).

Para los términos con dos campos de cada canal, escribamos \(A_{xy}=A(X,Y)\) y \(L_{xy}=L(X,Y)\). Dos reordenamientos son directos y dos intercambian aniquiladores, con signo menos; la suma es

$$
A_{xx}L_{yy}+L_{xx}A_{yy}-2\operatorname{Re}(A_{xy}L_{yx}).
\tag{50}
$$

Al integrar contra \(v(x-y)/2\) y sumar espines, el intercambio resta una forma de Coulomb no negativa de productos de orbitales, por la positividad de \(4\pi/|\xi|^2\). Lo mismo vale para orbitales auxiliares distintos; no hay autopares. Primero se justifican las identidades para núcleos acotados y luego se toma el límite: Hardy controla los términos directos y Cauchy–Schwarz controla los de intercambio mediante los directos.

La traza cinética de \(A\) da exactamente la parte electrónica de \(K_s\). Para un protón conservado, la rotación electrónica y las otras ramas son independientes de su coordenada y producen la parte protónica de \(K_s\). Definiendo \(K_d\) de igual forma en el canal trazado, la regla del producto da

$$
K_s=T-K_d+I,\qquad
I=\sum_i\left\langle
\frac{|\nabla s|^2+|\nabla d|^2}{2m_i}
\right\rangle.
\tag{51}
$$

En particular,

$$
|\nabla s|^2+|\nabla d|^2
=\frac{t|\nabla g|^2}{4g(1-tg)}
\le\frac{4tg}{R^2(1-tg)}.
\tag{52}
$$

Este error no se supone uniformemente acotado; se controla dentro de la estimación ponderada.

### A.3. Orbitales auxiliares y cota superior

Se fija \(q\) como el producto trasladado al cubo unidad de tres densidades unidimensionales, cada una el cuadrado normalizado de una función suave no negativa y compactamente soportada en \((-1/2,1/2)\). Por ejemplo, antes de normalizar, la raíz puede ser

$$
\exp\left(-\frac{1}{1-4x^2}\right)\mathbf1_{\{|x|<1/2\}}.
\tag{53}
$$

Sean \(u_j\) las funciones de distribución acumulada de los tres factores. Son independientes y uniformes en \([0,1]\) bajo \(q\), y sus derivadas primeras están acotadas. Con espín fijo, los orbitales

$$
\varphi_\ell=\sqrt q\,e^{2\pi i\ell\cdot u},\qquad \ell\in\mathbb Z^3,
\tag{54}
$$

son ortonormales; basta una rejilla cúbica para escoger \(n\) de ellos con \(|\ell|\le Cn^{1/3}\). En la sonda de la Sección 6,

$$
p=t\int gq,\qquad \eta=\frac{gq}{\int gq},\qquad
d^2q=p\eta,\qquad ct\le p\le t.
\tag{55}
$$

Las cotas de \(g\) y sus dos primeras derivadas en el cubo muestran que \(\eta\), sus derivadas hasta orden dos, \(\|\nabla\sqrt\eta\|_2\) y \(D_\eta\) están uniformemente acotados para \(R\ge1\). Por la regla del producto,

$$
\|\nabla(d\varphi_\ell)\|_2^2\le Ct(1+|\ell|^2).
\tag{56}
$$

Para \(\sigma=-1\), se mezclan los dos enteros contiguos a \(k/p\): si \(k/p=j+r\), \(j\in\mathbb N_0\), \(0\le r<1\), se elige \(j\) con probabilidad \(1-r\) y \(j+1\) con probabilidad \(r\). La densidad auxiliar transmitida en la rama con \(n\) orbitales es \(np\eta\). El promedio del número de pares es

$$
p^2\mathbb E[n(n-1)]
=k^2-p^2\left(\left\lfloor\frac{k}{p}\right\rfloor+r^2\right)
\le k^2.
\tag{57}
$$

Así, los términos directos con las partículas antiguas y la fuente dan \(-k\langle B_b\rangle\), y los nuevos pares cuestan a lo sumo \(D_\eta k^2/2\). La cinética adicional es a lo sumo

$$
Ct\,\mathbb E[n^{5/3}]
\le Ct^{-2/3}k^{5/3},
\tag{58}
$$

porque \(n\le Ck/t\) para \(k\ge1\) y \(n=0\) si \(k=0\). Para \(\sigma=+1\), se deja vacío el auxiliar electrónico y se añaden \(k\) protones etiquetados de masa \(m_p\), en producto de raíces de \(\eta\). Dan \(+k\langle B_b\rangle\), \(D_\eta k(k-1)/2\) y un coste cinético \(O(k)\). Esto prueba la cota superior (46).

### A.4. Restauración de partículas y cotas de los ínfimos

Denotemos por \(E_e(r)\) el ínfimo del sistema original con \(r\) electrones adicionales y por \(E_p(r)\) el ínfimo con \(r\) protones adicionales de masa \(m_p\). Se conserva la fuente fija y

$$
E_e(0)=E_p(0)=B(M).
\tag{59}
$$

**Monotonía por separación.** Si faltan etiquetas móviles, se toma un ensayo del sistema menor, compacto y arbitrariamente próximo a su ínfimo. Esto es lícito por densidad en \(H^1\) y Hardy, manteniendo la antisimetría. Para cada partícula faltante se añade un paquete normalizado de escala \(L\), con centro a distancia al menos \(L^2\) del soporte inicial y de los demás centros. La cinética añadida es \(O(L^{-2})\) y las interacciones nuevas tienden a cero a recuentos fijos. Para electrones, el producto exterior normalizado tiene el mismo coste por la disjunción de soportes. Si falta la fuente fija, se traslada el sistema entero lejos del origen. En consecuencia, el ínfimo del sistema mayor no supera al menor. No se requiere separación en el estado que generó un sector.

**Coste uniforme de un incremento.** En cualquier paso de una de las dos cadenas, sea \(E\) el nuevo ínfimo, \(J\) el número total de etiquetas incluida la fuente y \(U\) el potencial. Borrar la etiqueta \(i\) de un ensayo normalizado de energía a lo sumo \(E+\varepsilon\), por traza parcial o supresión de la fuente, produce un ensayo mixto para el ínfimo \(E_i\) del sistema reducido. Si \(U_i\) es la suma de pares incidentes y \(T_i=0\) para la fuente,

$$
0\le E_i-E\le\varepsilon-\langle T_i+U_i\rangle,\qquad
\sum_{i=1}^{J}(E_i-E)\le J\varepsilon-\langle T+2U\rangle.
\tag{60}
$$

La primera desigualdad es por separación. En la suma, cada término cinético aparece una vez y cada par dos veces.

En todos estos sistemas se tiene, como forma,

$$
\frac12T+U\ge-CJ.
\tag{61}
$$

Para verlo, la representación por bolas del § 5 con pesos iguales a uno da para Yukawa móvil una cota inferior \(-CJ-C\sum_{i\in e}\rho_i^{-1}\), donde \(\rho_i\) es la distancia del electrón al protón móvil más próximo (el término se omite si no hay protones). La parte regular cuesta a lo sumo \(CJ\) por positividad de su energía y sustracción de diagonales. Añadir la fuente fija y tomar \(\delta(x_i)\), distancia al centro positivo más cercano, deja el término \(-CJ-C\sum_{i\in e}\delta(x_i)^{-1}\). A protones fijos,

$$
\int\left(\frac1{\delta(x)}-1\right)_+^{5/2}dx
\le CJ\int(v-1)_+^{5/2}<\infty.
\tag{62}
$$

Lieb–Thirring y Young absorben la singularidad con una fracción de la cinética electrónica y un coste \(CJ\); después se integran las fibras protónicas. Esta estabilidad no usa la conclusión de inserción. Por (60)–(61), la suma de costes de borrado está acotada por \(J(\varepsilon+C)\).

En la cadena electrónica, cada borrado electrónico recupera el ínfimo anterior. En la cadena protónica, borrar un protón original permite reemplazarlo por el protón entrante de masa \(m_p\le m_j\), cuya cinética es mayor o igual; borrar uno añadido recupera el sistema anterior. Por tanto, todos los costes de borrado son no negativos, y borrar cualquiera de las etiquetas añadidas deja el ínfimo anterior. En cada paso hay al menos \(J/4\) etiquetas de la especie añadida, incluso si \(M=0\): en el paso \(r\ge1\), \(J=2M+3+r\), mientras que los electrones de la primera cadena son \(M+2+r\) y los protones de la segunda \(M+r\). El presupuesto (60), promediado sobre esas etiquetas, da un descenso por paso a lo sumo \(4(\varepsilon+C)\). Haciendo \(\varepsilon\to0\), el descenso es a lo sumo \(4C\). Sumando los pasos,

$$
E_e(r)\ge B(M)-Cr,\qquad E_p(r)\ge B(M)-Cr.
\tag{63}
$$

### A.5. Corrección central: contar huecos y no orbitales preparados

La cota inferior (45) no puede obtenerse comparando toda salida con el sistema ampliado por los \(n\) orbitales auxiliares preparados: eso daría un coste \(Cn\), no \(Cpn\). Tampoco se asigna procedencia a electrones indistinguibles ni se postula una distribución binomial. Se cuenta el exceso electrónico real en cada sector.

**1. Comparación con el exceso del sector.** Fijemos \(n\) en la rama electrónica. Sea \(I\) el conjunto de etiquetas protónicas conservadas y \(m\) el número electrónico de la primera salida. El sector puede tener cualquier correlación compatible con esos datos. Su energía está por encima de su propio ínfimo \(E(I,m)\). Para

$$
r_m=(m-N)_+,
$$

(63) implica

$$
E(I,m)\ge E_e(r_m)\ge B(M)-C(m-N)_+.
\tag{64}
$$

Para justificar la primera desigualdad, se restituyen los protones ausentes con sus masas originales y exactamente \((N-m)_+\) electrones. Si \(m>N\), no se añade ningún electrón: el sistema comparador ya tiene \(N+r_m=m\) electrones. No se restaura la reserva completa de \(n\) orbitales. El coste espectral medio de la rama queda acotado por \(C\,\mathbb E_n[(N_1-N)_+]\), donde \(N_1\) es el número electrónico de la primera salida y \(\mathbb E_n\) mantiene fijo el número preparado \(n\).

**2. Dominar el exceso por huecos observables.** Antes de trazar la segunda salida, el número total es \(N+n\), de modo que

$$
N_1+N_2=N+n,\qquad (N_1-N)_+=(n-N_2)_+.
\tag{65}
$$

En la segunda copia, sea \(S=s\,\operatorname{Ran}(P)\) el subespacio imagen de los \(n\) orbitales auxiliares y \(\Pi_S\) su proyector ortogonal. Como \(s\ge1-t>0\), \(\dim S=n\). Definimos el operador de número de ocupación

$$
N_{2,S}=d\Gamma_2(\Pi_S).
\tag{66}
$$

Este operador conmuta con \(N_1,N_2\); por Pauli, \(0\le N_{2,S}\le n\), y además \(N_{2,S}\le N_2\). Por cálculo espectral conjunto,

$$
(N_1-N)_+=(n-N_2)_+\le n-N_{2,S}.
\tag{67}
$$

No es necesario que \(N_{2,S}\) conmute con el Hamiltoniano del segundo canal, que no se evalúa.

**3. Esperanza de los huecos.** Por la matriz reducida de la segunda salida,

$$
\mathbb E_nN_{2,S}
=\operatorname{Tr}(\Pi_S\gamma_2)
\ge\operatorname{Tr}(\Pi_SsPs)
=\operatorname{Tr}(Ps^2)
=n-\sum_{j=1}^n\|d\varphi_j\|_2^2
=n-pn.
\tag{68}
$$

La desigualdad usa \(\gamma_2=d\gamma d+sPs\) y \(d\gamma d\ge0\). Se han sumado todas las ramas protónicas con sus probabilidades; no se presupone independencia entre el conjunto \(I\) y el número \(m\). De (67)–(68),

$$
\mathbb E_n[(N_1-N)_+]\le pn.
\tag{69}
$$

Al mezclar los dos valores contiguos de \(n\) con media \(k/p\), se obtiene \(\mathbb E[(N_1-N)_+]\le k\). En la rama protónica \(N_1\le N\) y cada sector se completa hasta el sistema \(E_p(k)\). Así, en ambos signos,

$$
E'\ge B(M)-Ck,
\tag{70}
$$

con \(C\) independiente de \(t\). Para \(k=0\) no hay coste espectral. El coste cinético de (58), distinto del coste espectral, sí crece al disminuir \(t\) y se absorbe mediante la optimización de la Sección 6.

### A.6. Ejemplo de la cuenta por sectores

Supóngase \(N=10\) electrones originales y \(n=100\) orbitales auxiliares con \(p=0.02\). La reserva aporta en media \(pn=2\) electrones, pero la rotación también puede sacar electrones antiguos de la primera salida; por ello \(\mathbb E N_1\) no tiene por qué ser \(12\). Además, conocer la media de \(N_1\) no basta: si una variable toma los valores \(8\) y \(12\) con igual probabilidad, su media es \(10\), pero su exceso positivo medio respecto de \(10\) es \(1\).

En un sector con \(N_1=13\), necesariamente \(N_2=97\). A lo sumo 97 de los 100 modos de \(S\) están ocupados, así que hay al menos tres huecos, suficientes para dominar el exceso de tres electrones. Si \(N_1=8\), el exceso es cero; los electrones faltantes se restituyen lejos del sistema sin coste en el límite variacional. La matriz reducida de la segunda salida asegura en media al menos 98 ocupaciones en \(S\); por tanto, el coste espectral medio es a lo sumo \(2C\), no \(100C\). No se supone que las transferencias sean lanzamientos independientes.

La comparación anterior por el número \(n\) de orbitales preparados no justificaba \(Ck\) uniformemente en \(t\); la cuenta por huecos lo corrige. Esto es distinto del cierre global: aun un término lineal \(Ck/t\) podría acotarse por \(\lambda k^2+C^2/(4\lambda t^2)\) con \(\lambda>0\), dejando una constante admisible al fijar \(t\). La revisión no necesita ese rodeo: A.5 prueba directamente la cota más fuerte. La potencia \(5/3\) del coste cinético se absorbe por separado en la Sección 6.

## Apéndice B. Referencias y correspondencias

### Punto de partida

- A. Villar García, “The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen,” artículo 3. De este manuscrito se toman el modelo, la fórmula de solapamiento de bolas, la estabilidad a corto alcance, los criterios de momento compacto y el argumento de borrado de etiquetas. La comparación adaptativa de dos canales y la cota local de este artículo se proponen por separado.
- “Local field coercivity and sharp-charge obstructions for charge-two insertion,” nota de investigación del proyecto. Sus estimaciones de coercividad en cavidades y sus obstrucciones para sectores de carga abruptos motivan el uso de pesos suaves y la comparación relativa al ínfimo.
- A. Villar García, “Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds,” artículo 2, suplemento, secciones S.4–S.5. Allí se distingue la condición sobre sucesiones minimizantes de una condición sobre estados cualesquiera con energía extensiva.

### Herramientas y artículos relacionados

- E. H. Lieb y W. E. Thirring, “Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities,” en *Studies in Mathematical Physics* (Princeton University Press, Princeton, 1976), pp. 269–303. Se usa la desigualdad cinética tridimensional para matrices de densidad fermiónicas con dos espines: \(\int\rho^{5/3}\le C\operatorname{Tr}(-\Delta\gamma)\), \(0\le\gamma\le1\).
- C. Hainzl, M. Lewin y J. P. Solovej, “The Thermodynamic Limit of Quantum Coulomb Systems. Part II. Applications,” *Advances in Mathematics* **221**, 488–546 (2009), [doi:10.1016/j.aim.2008.12.011](https://doi.org/10.1016/j.aim.2008.12.011), teorema 1. Proporciona la formulación electrostática de cargas unitarias citada en el argumento. Alternativamente, la estabilidad usada en el apéndice se obtiene dando peso uno a cada partícula, usando la positividad de la energía de \(K\) menos las diagonales, y aplicando Lieb–Thirring con la cinética media para obtener \(T/2+U\ge-CJ\).
- A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” artículo 1, *Journal of Mathematical Physics*, manuscrito JMP26-AR-03716 (en revisión). Se usa como contexto para las comparaciones de inserción protónica.
- A. Villar García, “Spin-resolved nuclear deletion and insertion in mobile Coulomb systems,” artículo 6, *Journal of Mathematical Physics*, manuscrito JMP26-AR-03794 (en revisión). Se cita para delimitar el papel de la simetría nuclear; el resultado presente se formula para protones etiquetados.
- A. Villar García, “Coulomb insertion at a prescribed electron chemical potential,” artículo 7, *Journal of Mathematical Physics*, manuscrito JMP26-AR-03796 (en revisión). Su selección de sectores electrónicos a potencial químico fijado es distinta de la comparación a número de electrones fijo considerada aquí.

### Notación del apéndice

En el Apéndice A, \(F_b\) designa la media del potencial medido \(B_b\), no el campo integrado \(F\) de la Sección 3; \(n\) designa el número de orbitales auxiliares y no el conteo ponderado; \(P\) en la construcción fermiónica designa el proyector auxiliar. Los promedios se toman respecto de la entrada de una sola rama normalizada.

## Disponibilidad de datos

No se emplean datos numéricos ni resultados computacionales.

## Conflicto de intereses

El autor declara no tener conflictos de intereses.

## Referencias bibliográficas

1. A. Villar García, “A Uniform Bound on Proton Insertion in Finite Coulomb Systems with Mobile, Labeled Nuclei,” *Journal of Mathematical Physics*, manuscrito JMP26-AR-03716 (en revisión).
2. A. Villar García, “Nuclear insertion in mobile Coulomb systems: Ionization budgets and higher-charge bounds,” *Journal of Mathematical Physics*, manuscrito JMP26-AR-03728 (en revisión).
3. A. Villar García, “The Charge-Two Insertion Problem: Short-range stability and particle restoration in hydrogen,” *Journal of Mathematical Physics*, manuscrito JMP26-AR-03755 (en revisión).
4. A. Villar García, “Spin-resolved nuclear deletion and insertion in mobile Coulomb systems,” *Journal of Mathematical Physics*, manuscrito JMP26-AR-03794 (en revisión).
5. A. Villar García, “Coulomb insertion at a prescribed electron chemical potential,” *Journal of Mathematical Physics*, manuscrito JMP26-AR-03796 (en revisión).
6. E. H. Lieb y W. E. Thirring, “Inequalities for the moments of the eigenvalues of the Schrödinger Hamiltonian and their relation to Sobolev inequalities,” en *Studies in Mathematical Physics* (Princeton University Press, Princeton, 1976), pp. 269–303.
7. C. Hainzl, M. Lewin y J. P. Solovej, “The Thermodynamic Limit of Quantum Coulomb Systems. Part II. Applications,” *Advances in Mathematics* **221**, 488–546 (2009), [doi:10.1016/j.aim.2008.12.011](https://doi.org/10.1016/j.aim.2008.12.011).
