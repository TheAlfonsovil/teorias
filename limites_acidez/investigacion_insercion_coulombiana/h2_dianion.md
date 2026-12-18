# Dos protones y cuatro electrones: ¿dianión o continuo?

Este cálculo sigue el caso \(M=2\) de la [nota sobre agregados pequeños](./agregados_pequenos_q2.md). La pregunta es si el precursor con dos protones y cuatro electrones tiene una energía \(D_2\) inferior a \(A_2\), el umbral de \(\mathrm H_2\) neutro más dos electrones libres. La diferencia \(a_2=A_2-D_2\) es la corrección que resta ganancia al formar helio.

**Resultado del barrido:** cerca de la distancia de equilibrio de \(\mathrm H_2\), los dos electrones extra ocupan funciones cada vez más extendidas y la energía se acerca al umbral neutro de la misma base **desde arriba**. Al separar mucho los protones sí aparece otra solución, compatible con dos hidruros. Esta no compite en energía con el mínimo molecular en el barrido. El cálculo favorece la interpretación de un fondo de disociación, pero **no certifica \(a_2=0\)**.

## 1. Qué se calculó

Para cada separación nuclear \(R\), diagonalizamos el Hamiltoniano electrónico coulombiano con dos protones **fijos**, incluyendo la repulsión \(1/R\). Se comparan dos, tres y cuatro electrones en la misma base. Son cálculos FCI (interacción de configuraciones completa): se incluyen todos los determinantes que permite la base espacial para cada sector \(S_z=0,\tfrac12,0\), respectivamente. Todo multiplete de los números pares o impares correspondientes contiene ese \(S_z\). Esto no elimina el error de base.

La base local tiene tres gaussianas primitivas \(s\) por protón, de exponentes \(0.16885540,\ 0.62391373,\ 3.42525091\). Se barrió \(R=0.65\) a \(32\) bohr en 16 puntos, con y sin tres funciones difusas en el punto medio de exponentes \(\alpha,4\alpha,16\alpha\). También se probaron gaussianas difusas separadas en el eje internuclear. En una segunda base local se agregó una gaussiana de exponente \(0.035\) a cada protón para representar mejor los hidruros en el régimen estirado; se incluyó una prueba de este canal a \(128\) bohr.

La prueba sigue dos observables:

- \(E_4^{\rm FCI}(R)-E_2^{\rm FCI}(R)\), que indica cuánto cuesta representar los electrones de más **en esa base**;
- la ocupación esperada de las funciones difusas después de proyectarlas perpendicularmente a la base local. Que sea casi dos y que su tamaño crezca al reducir el exponente es compatible con dos electrones en fuga, no con un orbital molecular de tamaño estable.

## 2. Cerca de la molécula neutra

Resultados a \(R=1.40\) bohr. Los tres valores de energía de una misma fila usan exactamente la misma base. En la última familia hay dos funciones difusas, centradas en \(z=\pm\alpha^{-1/2}\) alrededor del punto medio.

| Base local | Funciones difusas | \(E_4^{\rm FCI}-E_2^{\rm FCI}\) (Ha) | Ocupación difusa (4 electrones) |
| --- | --- | ---: | ---: |
| 3 por protón | Ninguna | \(+0.852615874\) | 0 |
| 3 por protón | Punto medio, \(\alpha=10^{-2}\) | \(+0.128760628\) | 1.980893 |
| 3 por protón | Punto medio, \(\alpha=10^{-4}\) | \(+0.009286225\) | 2.000034 |
| 3 por protón | Punto medio, \(\alpha=10^{-6}\) | \(+0.000863912\) | 2.000000 |
| 4 por protón | Desplazadas, \(\alpha=10^{-6}\) | \(+0.000488970\) | 2.000000 |
| 4 por protón | Desplazadas, \(\alpha=10^{-10}\) | \(+0.000004859\) | 2.000000 |

La última diferencia es **unos \(0,132\) meV**, pero **no es una estimación del error en \(a_2\)**. Es el coste residual de representar los dos electrones extra cerca del continuo en esta diagonalización. La escala de ese coste se entiende: para gaussianas de ancho proporcional a \(\alpha^{-1/2}\), la cinética es \(O(\alpha)\). La repulsión de dos paquetes de ese ancho separados a distancia proporcional a \(\alpha^{-1/2}\) es \(O(\sqrt\alpha)\). Al reducir \(\alpha\) de \(10^{-6}\) a \(10^{-10}\) en la misma familia desplazada, la diferencia cae por un factor cercano a 100, de acuerdo con esa segunda escala.

La prueba de precisión absoluta es mucho más exigente. A \(R=1.40\), la base ampliada da \(E_2^{\rm FCI}\simeq-1.14629316\) Ha. Pachucki [1] reporta \(-1.1744759314\) Ha a \(R=1.4011\) bohr para el neutro. La discrepancia cercana a \(0.028\) Ha (\(0,77\) eV) muestra que acercar los electrones libres al continuo **no** equivale a describir el núcleo molecular con precisión de meV. No se resta la discrepancia del neutro a mano de la energía de cuatro electrones.

## 3. Estirar la molécula cambia qué queda localizado

Resultados con cuatro gaussianas locales por protón y dos difusas desplazadas con \(\alpha=10^{-6}\). Las energías están en Ha.

| \(R\) (bohr) | \(E_2^{\rm FCI}\) | \(E_3^{\rm FCI}\) | \(E_4^{\rm FCI}\) | Ocupación difusa (4 electrones) |
| ---: | ---: | ---: | ---: | ---: |
| 1.40 | −1.146293 | −1.146292 | −1.145804 | 2.000000 |
| 4 | −1.007662 | −1.019866 | −1.019010 | 1.000000 |
| 8 | −0.994301 | −1.010987 | −1.010131 | 1.000000 |
| 32 | −0.994264 | −1.005745 | −1.004889 | 1.000002 |
| 128 | −0.994264 | −1.005745 | −1.009413 | 0.000012 |

A \(4\) y \(8\) bohr **sí** se obtiene una energía de cuatro electrones menor que la del neutro a la **misma** distancia, pero hay aproximadamente un electrón en la parte difusa y la energía queda por encima de la de tres electrones. A \(128\) bohr, la solución de cuatro electrones queda por debajo de ambas y casi no ocupa la parte difusa. Es coherente con dos hidruros separados salvo por la repulsión \(+1/R\). Ni esa rama ni la de tres electrones a \(4\) y \(8\) bohr alcanzan el mínimo neutro del barrido (\(\simeq-1.14709\) Ha entre los puntos y bases probados). La distinción **umbral a esa geometría frente a umbral tras relajarla** evita interpretar falsamente la tabla como evidencia de un dianión estable.

El barrido no hace espectroscopia de resonancias: el método discretiza el continuo. Que el sistema \(e^-+\mathrm H_2\) tenga resonancias de dispersión [2] no implica que exista un dianión bajo el umbral fundamental.

## 4. Qué falta para decidir el caso móvil

Sean \(U_2,U_4\) los fondos electrónicos **exactos** de núcleos fijos como funciones de \(R\), y \(u_n=\inf_R U_n(R)\). La comparación por secciones y la cinética nuclear positiva dan \(A_2\ge u_2\) y \(D_2\ge u_4\). Por otro lado, la separación de dos electrones da \(D_2\le A_2\). Por tanto,

$$
0\le a_2\le (A_2-u_2)+(u_2-u_4).
$$

El segundo sumando también es no negativo por separación en el problema fijo. Esta desigualdad marca qué habría que certificar: una **cota inferior** global de \(u_4\) y un control del movimiento de los protones. Incluso demostrar \(u_4=u_2\) no demostraría por sí solo \(D_2=A_2\). Los valores FCI son resultados variacionales superiores y solo cubren puntos muestreados; no proporcionan la cota inferior que falta.

**Decisión práctica:** usar \(a_2=0\) como hipótesis de trabajo es coherente con el diagnóstico cerca del mínimo molecular. No lo usaría como dato demostrado, ni a precisión de meV. El resultado útil del cálculo es que la aparente penalización de cuatro electrones desaparece al darles espacio, y que un cruce por debajo del neutro en la zona estirada no decide el fondo relajado.

## Reproducción

El [script FCI](./fci_h2_dianion.py) usa NumPy y SciPy, integrales gaussianas analíticas y diagonalización simétrica. Imprime las energías y la ocupación difusa, y comprueba ortonormalidad, simetría de la matriz y residuo del autovector. En PowerShell:

```powershell
$env:OPENBLAS_NUM_THREADS = '1'
python .\fci_h2_dianion.py
```

1. K. Pachucki, [*Born-Oppenheimer potential for H₂*](https://doi.org/10.1103/PhysRevA.82.032509), *Phys. Rev. A* **82**, 032509 (2010).
2. D. Rabli y M. A. Morrison, [*Importance of Nonresonant Scattering in Low-Energy Dissociative Electron Attachment to Molecular Hydrogen*](https://doi.org/10.1103/PhysRevLett.97.013201), *Phys. Rev. Lett.* **97**, 013201 (2006).
