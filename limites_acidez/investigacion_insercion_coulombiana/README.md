# Inserción nuclear en sistemas coulombianos: alcance y extensiones

**Nota de investigación independiente.** El [manuscrito enviado](../entrega/manuscript_v5.md) queda intacto. Los resultados de esta carpeta son derivaciones a partir de su modelo, no resultados revisados por pares ni afirmaciones de prioridad.

## Resultados

La [revisión de cierre](revision_y_lineas_abiertas.md) recoge el estado de las demostraciones, la corrección de signo y las preguntas pendientes. También prueba una cota uniforme para una carga suavizada y reduce el caso puntual a controlar un único término de corto alcance.

| Pregunta | Resultado |
| --- | --- |
| ¿Se puede afinar el Teorema 4 sin reducir su generalidad? | Sí. La [cota refinada](cota_refinada.md) conserva las hipótesis y no necesita separar los casos rico y pobre en hidrógeno. Para el ejemplo del apéndice A.4, la constante pasa de aproximadamente **3,30 millones a 297 000 eV**. Sigue siendo una cota de existencia, no una escala química. |
| ¿Se puede insertar más de un protón? | Sí. La [extensión](extension_carga.md) da una cota uniforme en el tamaño para un número fijo de protones añadidos, incluidos los pasos intermedios no neutros. |
| ¿Se puede insertar un único núcleo de carga $q>1$? | Se obtiene una cota uniforme para familias con suficiente carga nuclear de comparación, bajo una condición explícita de masa. Para $q$ fijo y composición arbitraria, esta nota no resuelve el problema. Una constante común para todo $q$ sin cota superior es imposible, incluso sin precursores moleculares. |

## Tercera etapa: un núcleo de carga alta sin restricción de composición

El [desdoblamiento variacional](carga_alta_desdoblamiento.md) compara un núcleo de carga $q$ con $q$ protones mediante paquetes centrados en su posición. Para $q$ fijo, mejora la cota de crecimiento de $O(N^{2/3})$ a **$O(N^{6/11})$** sin restringir la composición del precursor. Aísla además el control que falta para pasar a $O(1)$: un exceso de atracción con peso de corto alcance alrededor del núcleo, con la repulsión local retenida. No se ha demostrado aún una cota uniforme.

El [tercer manuscrito](manuscript3.md) estudia el caso $q=2$ en hidrógeno puro. Demuestra que sustituir la referencia dianiónica por hidrógeno neutro cambia la ganancia en una cantidad uniformemente acotada y obtiene un desdoblamiento que conserva exactamente la interacción con el precursor, a cambio de un coste cinético condicional. El caso puntual sigue sin cota uniforme ni contraejemplo espectral.

La [nota sobre agregados pequeños](agregados_pequenos_q2.md) separa la formación de helio de las correcciones del agregado para 0, 1, 2, 4 y 6 protones. Distingue las cotas espectrales de las escalas físicas estimadas con espectroscopia y un potencial molecular.

## Segunda etapa: inserción, ionización y fragmentación

- [Inserción e ionización comparten un presupuesto energético](cotas_ionizacion_y_carga.md). La suma de las energías de extraer un núcleo, más $N$ veces la primera ionización electrónica, no supera $-3E$. En productos neutros de solo isótopos de hidrógeno esto da $S+I\le3(-E)/N$, que puede ponerse en escala química cuando se conocen cotas fiables para las dos entradas.
- [Una cota uniforme por protón para cualquier carga neta](cotas_ionizacion_y_carga.md#2-una-cota-uniforme-por-protón-incluso-para-iones-muy-negativos). Combinando el argumento móvil con el corte de máxima ionización de Lieb aplicado a las secciones electrónicas, el coste total de neutralizar con $p$ protones es $O(p)$, sin fijar $p$ antes de aumentar el tamaño.
- [Enlace estricto y reducción a fragmentos ligados](fragmentacion_y_enlace.md). Para cualquier $q>0$ la ganancia es estrictamente positiva si el precursor tiene carga negativa. Si el producto es neutro, para acotar la ganancia máxima basta estudiar productos con fondo interno ligado. Esto reduce el problema de carga mayor y composición arbitraria; no lo resuelve.

## Qué significa el resultado

**Estabilidad de un incremento.** Si $E_-$ y $E_+$ son los fondos espectrales antes y después de la inserción, $0\le E_--E_+\le C$ descarta una ganancia arbitraria de energía por añadir un protón, aunque crezca el sistema. Esto es distinto de la estabilidad extensiva $E\ge -BN$: restar dos cotas inferiores no controla la diferencia. El argumento de la cota superior por sí solo no garantiza ganancia estricta; esta se obtiene [por atracción entre fragmentos](fragmentacion_y_enlace.md), sin que eso localice al protón ni descarte otros canales de disociación.

**Qué es independiente de la geometría.** No se prescribe una geometría de partida ni de llegada: se comparan dos sistemas que pueden relajarse y disociarse por completo. No hay una afirmación uniforme sobre cada configuración nuclear congelada ni sobre cada sitio de inserción. Precisamente esa distinción permite que el modelo de capas del apéndice B tenga un coste congelado divergente sin contradecir el teorema.

**Alcance espectral.** La cota se aplica al ínfimo de cada Hamiltoniano, sea o no un autovalor tras separar el centro de masa. La comparación no requiere un estado ligado ni un perfil local de apantallamiento. No controla la variación de todo el espectro, las brechas, los estados excitados ni la distancia a otros umbrales; los espacios de estados de los dos Hamiltonianos son distintos.

**Límite de muchos cuerpos.** Para cualquier sucesión del modelo con $N\to\infty$, $(E_+-E_-)/N\to0$ y la diferencia sin normalizar permanece en un intervalo compacto común. Esto da subsucesiones convergentes de energías de inserción, no un límite único. Para identificar un potencial químico, un defecto de volumen infinito o una energía libre de inserción hacen falta un límite concreto, condiciones de contorno y control adicional de los términos de orden uno. La cota en espacio libre no se transfiere automáticamente a cajas, sólidos periódicos, medios con reservorios ni temperatura positiva.

**Sobre las hipótesis y la novedad.** No imponer simetría nuclear hace admisibles los intercambios de coordenadas utilizados en la prueba, pero no demuestra el mismo resultado dentro de un sector bosónico o fermiónico físico: cotar la diferencia de dos fondos no restringidos no acota la diferencia de sus restricciones. Tampoco se ha identificado aquí un teorema anterior sobre el mismo incremento al que se le hayan eliminado hipótesis. La aportación que merece contrastar con la literatura es el control de orden uno al variar la composición nuclear a número de electrones fijo en el Hamiltoniano de muchos cuerpos, no la ausencia de hipótesis por sí sola.

## Literatura de contraste

- [Lieb y Seiringer, *The Stability of Matter in Quantum Mechanics*](https://doi.org/10.1017/CBO9780511819681) y [Lieb, revisión de estabilidad](https://arxiv.org/abs/math-ph/0401004): proveen el marco para controlar energías totales. Aquí se necesita además una comparación variacional entre composiciones.
- [Nam, *The Ionization Problem in Quantum Mechanics*](https://arxiv.org/html/2206.15393v1): en el problema atómico que revisa se varía el número de electrones manteniendo fijo el núcleo. Sus preguntas sobre carga máxima o energías de ionización no son equivalentes a esta inserción nuclear.
- [Hainzl, Lewin y Solovej, *The Thermodynamic Limit of Quantum Coulomb Systems. Part II*](https://arxiv.org/abs/0806.1709): establecen convergencia de energía libre por volumen en varios modelos, incluidos núcleos cuánticos. La existencia de un límite extensivo no identifica una diferencia de orden uno.
- [Cancès, Deleurence y Lewin, *A New Approach to the Modelling of Local Defects in Crystals*](https://arxiv.org/abs/math-ph/0702071): estudian un defecto sobre un cristal periódico en Hartree–Fock reducido y el límite de superceldas. Es una comparación útil para plantear un límite de defecto, no un antecedente equivalente para núcleos móviles en el Hamiltoniano exacto.

Esta revisión delimita resultados cercanos; no establece prioridad bibliográfica.
