# ¿Qué pasa con la inserción de carga dos en los agregados pequeños?

Estudiamos \(M=0,1,2,4,6\) protones y \(M+2\) electrones antes de la inserción. Después se añade un núcleo desnudo de carga \(+2\), con masa de \({}^4\mathrm{He}\) para las cifras. Como en los [manuscritos segundo](./manuscript2.md) y [tercero](./manuscript3.md), los núcleos son móviles, los electrones son antisimétricos y se permite la disociación completa. No se fuerza un dianión ligado ni se confunde el producto neutro con \(\mathrm{HeH}^+\).

**Lo que se ve al quitar el fondo atómico:** formar helio a partir del núcleo y dos electrones ya está en la escala de **79 eV**, incluso sin hidrógeno alrededor. En el caso molecular \(\mathrm{He}\cdots\mathrm H_2\), la profundidad calculada del pozo de interacción es de **1,37 meV**. Son dos energías distintas. El contraste es informativo, pero no demuestra que todas las configuraciones del Hamiltoniano exacto estén dominadas por ese canal.

## 1. Una comparación que separa las escalas

Sean \(A_M\) la energía del hidrógeno neutro con \(M\) protones, \(D_M\) la del precursor con dos electrones extra, \(B_M\) la del producto neutro con el núcleo de carga dos, y \(E_{\rm He}=B_0\) la del helio aislado. Son fondos espectrales, no energías a geometría fija. Definimos:

$$
a_M=A_M-D_M,\qquad
b_M=A_M+E_{\rm He}-B_M.
$$

Ambos son no negativos. \(a_M\) mide cuánto se gana al dar los dos electrones al precursor, **en lugar de dejarlos libres**. \(b_M\) mide cuánto puede bajar el producto **por debajo de helio neutro y el agregado neutro separados**. Este descenso puede deberse a enlace débil, reorganización o un canal de fragmentación distinto; no es necesariamente la energía de un único enlace.

La ganancia original se descompone exactamente así:

$$
\boxed{S_2(M)= -E_{\rm He}+b_M-a_M.}
$$

Las dos correcciones pueden compensarse. Por eso, **una tabla de \(S_2\) sin restar el fondo atómico puede ocultar el fenómeno que interesa**. En vista de \(0\le a_M\le 6b_{\rm H}\) del tercer manuscrito, la pregunta de crecimiento sin cota puede estudiarse directamente sobre \(b_M\).

## 2. Caso vacío y caso de un protón: resultados exactos del modelo

| Protones | Precursor | Producto o canal de referencia | Qué se puede afirmar |
| ---: | --- | --- | --- |
| 0 | Dos electrones libres | \(\mathrm{He}\) | \(a_0=b_0=0\). La ganancia es exactamente el coste de arrancarle ambos electrones al helio. |
| 1 | \(\mathrm H^{2-}\) o un umbral | \(\mathrm{He}+\mathrm H\) | El tercer electrón del precursor puede aportar como máximo **0,030 eV** respecto a \(\mathrm H^-+e^-\). No se supone que el dianión esté ligado. |

Para \(M=0\), la cota variacional del [segundo manuscrito, ec. (35)](./manuscript2.md) da \(S_2(0)\ge 729\mu_{\rm He}/256\) Ha, con \(\mu_{\rm He}=m_{\rm He}/(1+m_{\rm He})\), es decir, al menos \(77,47\) eV redondeando hacia abajo. En espectroscopia, la suma de las dos ionizaciones sucesivas de \({}^4\mathrm{He}\) es \(24,587387+54,417760=79,005147\) eV [1]. Esta última cifra es una referencia física, no una igualdad numérica para el Hamiltoniano no relativista.

### Una cota pequeña para el tercer electrón de hidrógeno

Escribimos \(E_n^{\rm fix}\) para el átomo con \(n\) electrones y el protón fijo, y \(E_n^{\rm mob}\) para el protón móvil. Lieb [2] da \(N_c<2Z+1\) para un átomo fijo. Con \(Z=1\) ello excluye que tres electrones tengan un fondo por debajo del umbral de dos: \(E_3^{\rm fix}=E_2^{\rm fix}\). No aplicamos ese teorema al protón móvil.

La separación del centro de masa da \(E_n^{\rm mob}\ge E_n^{\rm fix}\). Para \(n=2\) se puede acotar el retroceso también por arriba: la corrección cinética es \(P^2/(2m_p)\), con \(P=p_1+p_2\), y \(P^2\le 2(p_1^2+p_2^2)\). Por escalado coulombiano,

$$
E_2^{\rm mob}\le \frac{E_2^{\rm fix}}{1+2/m_p}.
$$

Como \(E_2^{\rm fix}\ge-1\) Ha al descartar la repulsión electrónica, por separación de un electrón y estas comparaciones obtenemos

$$
0\le E_2^{\rm mob}-E_3^{\rm mob}
\le E_2^{\rm mob}-E_2^{\rm fix}
\le \frac{2}{m_p+2}\ {\rm Ha}
<0{,}030\ {\rm eV}.
$$

Esto no demuestra igualdad con el umbral móvil, pero acota de forma rigurosa el error de usarlo. Para orientarse, la afinidad electrónica medida de \(\mathrm H\) ronda \(0,7542\) eV [3]; por tanto la escala del canal \(\mathrm{He}+\mathrm H\) es \(79,005-0,754\simeq 78,25\) eV antes de contar el tercer electrón y \(b_1\). Una cota inferior estrictamente dentro del modelo, sin usar espectroscopia, es

$$
S_2(1)\ge \frac{729\mu_{\rm He}}{256}-1+\frac{\mu_p}{2}\ {\rm Ha}
>63{,}86\ {\rm eV}.
$$

Aquí se usa \(D_1=E_3^{\rm mob}\ge-1\) Ha y \(B_1\le E_{\rm He}-\mu_p/2\) por el canal separado. Es una cota inferior conservadora, no una predicción de la ganancia ni una prueba de que exista un complejo neutro ligado.

## 3. Dos protones: qué comparar primero

El [barrido FCI posterior](./h2_dianion.md) estudia por separado el límite de electrones difusos y el canal de dos hidruros, con protones fijos. Favorece el umbral neutro cerca del equilibrio sin certificar el fondo con protones móviles.

El precursor tiene cuatro electrones. Las alternativas incluyen \(\mathrm H_2+2e^-\), \(\mathrm H_2^-+e^-\) (cuyo fondo puede ser a su vez un umbral) y \(\mathrm H^-+\mathrm H^-\), además de un posible fondo de cuatro electrones por debajo de todos esos canales. **Ni el mero recuento de electrones ni el teorema atómico anterior deciden \(D_2=A_2\)**: el límite de Lieb para dos centros fijos permite cuatro electrones.

Hay un descarte útil a escala física: dos hidruros separados quedan aproximadamente **2,97 eV por encima** de \(\mathrm H_2+2e^-\). Ambos canales se pueden referir a \(2\mathrm H+2e^-\): el primero baja en dos afinidades de \(\mathrm H\) y el segundo en la energía de disociación \(D_0(\mathrm H_2)\simeq4,478\) eV. La resta \(4,478-2(0,7542)\) da el margen. Es una comparación espectroscópica entre canales, no una cota inferior sobre \(D_2\). No descarta un estado con ambos protones dentro del mismo fragmento cargado.

Por el lado neutro, Bakr, Smith y Patkowski [4] calculan el dímero \({}^4\mathrm{He}\cdots\mathrm H_2\) con un potencial *ab initio* y obtienen un estado ligado en ese modelo. A la longitud H–H vibracionalmente promediada, reportan un pozo de \(15,870\pm0,065\) K en unidades de \(k_B\), o unos \(1,37\) meV. **La profundidad del pozo no es la energía de enlace**, porque el movimiento relativo cuesta energía cinética. Tampoco es una cota para \(b_2\) del Hamiltoniano completo. Sí da una referencia concreta para ordenar el trabajo: si se pretende obtener una predicción en la escala de meV, hay que controlar \(a_2\) y localizar el umbral del producto, no simplemente calcular su energía total.

## 4. Cuatro y seis protones: un control en un modelo molecular

Como prueba de escala, tomemos \(k=M/2\) moléculas de hidrógeno de longitud interna fija y un átomo de helio. Sea \(K\) el Hamiltoniano efectivo del agregado de \(k\) moléculas, que puede incluir movimiento, rotaciones e interacciones \(\mathrm H_2\)–\(\mathrm H_2\). Añadimos el helio con cinética no negativa y una suma de potenciales de pares \(\sum_{j=1}^k v_j\), sin términos nuevos de tres cuerpos. Si cada \(v_j\ge-v_0\) y tiende a cero al separarse, la ganancia efectiva respecto a helio y el mismo agregado separados satisface

$$
0\le b^{\rm pares}_{2k}\le k v_0 .
$$

La cota inferior es separación a infinito. Para la superior basta conservar \(K\) sin cambio, descartar la cinética del helio y usar la cota inferior de cada potencial. No se fija la geometría del agregado ni se supone que todos los pares puedan estar simultáneamente en su mínimo. Si **se adopta** \(v_0=k_B(15,870\ {\rm K})\) como profundidad del potencial efectivo, salen estos techos ilustrativos:

| \(M\) | Agregado en el modelo | Techo sobre \(b^{\rm pares}_M\) |
| ---: | --- | ---: |
| 2 | Una \(\mathrm H_2\) | \(1,37\) meV |
| 4 | Dos \(\mathrm H_2\) | \(2,74\) meV |
| 6 | Tres \(\mathrm H_2\) | \(4,10\) meV |

No son energías de enlace calculadas para tres agregados, ni cotas sobre \(b_M\). El modelo excluye captura de electrones, ruptura de enlaces H–H y cambios del entorno electrónico que no sean aditivos por pares. En particular **no calcula \(a_4\) ni \(a_6\)**, y sus techos aumentan linealmente con \(k\), por lo que tampoco prueban saturación. Sí muestran que en este canal molecular concreto la corrección neutra admisible es diminuta frente al fondo atómico de formación de helio.

Hay además un control exacto, independiente de ese modelo. Si el producto óptimo se disocia en fragmentos neutros y el fragmento que contiene el helio tiene \(j<M\) protones, entonces

$$
b_M\le b_j.
$$

En efecto, para esa partición \(B_M=B_j+\sum_\ell A_{k_\ell}\) por la descomposición del [segundo manuscrito, §4.3](./manuscript2.md), mientras que \(A_M\le A_j+\sum_\ell A_{k_\ell}\) por separación. En particular, si para \(M=4\) o \(6\) el producto se realiza como \(\mathrm{He}\cdots\mathrm H_2\) más fragmentos neutros separados, añadir esos espectadores **no aumenta** la corrección respecto a \(b_2\). Para observar \(b_4\) o \(b_6\) mayor que todos los valores de tamaños inferiores, no basta con repetir el mismo complejo y alejar el resto: la energía tiene que quedar por debajo de todas las particiones.

## 5. Qué hemos visto y qué medir después

- **\(M=1\):** se puede sustituir el precursor por el umbral del hidruro más un electrón con un error máximo de \(0,030\) eV para el modelo no relativista. Eso es un control de un fondo espectral, no una suposición de química.
- **\(M=2\):** ya se pueden distinguir dos señales: el canal con dos hidruros separados es desfavorable frente a hidrógeno molecular más electrones libres, mientras que el complejo neutro de helio con hidrógeno molecular tiene una escala de interacción del orden del meV. Ninguna señal determina por sí sola la ganancia.
- **\(M=4,6\):** el cálculo de pares solo calibra el canal molecular. La comparación exacta indica cómo detectar algo distinto: una corrección \(b_M\) mayor que la de los fragmentos menores, no solo una energía total más negativa.

El siguiente cálculo de mayor valor sería **\(a_2\)**, buscando primero si \(D_2\) cae por debajo de \(\mathrm H_2+2e^-\) y separando ese problema de cualquier resonancia. Habría que comprobar la convergencia hacia el continuo y contra canales disociados: un orbital difuso en una base finita no prueba un estado ligado. Solo después tiene sentido usar esos mismos controles con cuatro y seis protones. No se han obtenido aquí los fondos completos de esos agregados ni una tendencia fiable con el tamaño.

## Referencias

1. NIST, [*Atomic Data for Helium*](https://physics.nist.gov/PhysRefData/Handbook/Tables/heliumtable1.htm), umbrales de ionización de \({}^4\mathrm{He}\).
2. E. H. Lieb, [*Bound on the maximum negative ionization of atoms and molecules*](https://doi.org/10.1103/PhysRevA.29.3018), *Phys. Rev. A* **29**, 3018 (1984).
3. NIST Chemistry WebBook, [*Hydrogen, atomic: Ion Energetics*](https://webbook.nist.gov/cgi/cbook.cgi?ID=C12385136&Units=SI&Mask=20#Ion-Energetics). Para \(D_0(\mathrm H_2)\) se puede usar el ciclo con el umbral de disociación en pares iónicos recogido en el [primer manuscrito, §2](./manuscript.md): \(D_0=E_{\rm ion\ pair}-{\rm IE}(\mathrm H)+{\rm EA}(\mathrm H)\).
4. B. W. Bakr, D. G. A. Smith y K. Patkowski, [*Highly accurate potential energy surface for the He–H₂ dimer*](https://doi.org/10.1063/1.4824299), *J. Chem. Phys.* **139**, 144305 (2013).
