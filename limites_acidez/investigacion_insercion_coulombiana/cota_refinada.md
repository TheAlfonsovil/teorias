# Una cota refinada para el Teorema 4

Se usan las hipótesis, unidades atómicas y espacio de estados del [manuscrito v5](../entrega/manuscript_v5.md). En particular, la inserción conserva el número $N$ de electrones, el sistema final es neutro y los núcleos son móviles y etiquetados. Los pasos de traza parcial, separación al infinito y dilatación se toman de A.1–A.2.

## Enunciado

Sea $B_{\rm el}$ una constante tal que $T_e+V\ge -B_{\rm el}N$ sin usar cinética nuclear, uniformemente sobre las configuraciones nucleares (por ejemplo, la de A.4). Para cada núcleo final de carga $z_j\ge2$ y masa $m_j$, sea

$$
\lambda_j=\frac{z_j(m_j/m_p-1)}{z_j-1},
\qquad
k=\max_{j:z_j\ge2}(1+\lambda_j),
$$

con $k=0$ si no hay ninguno. Entonces, escribiendo $S=E_--E_+$ y $e_+=-E_+/N$,

$$
0\le S\le (3+k)e_+-k\,\frac{e_+^2}{B_{\rm el}}
\le B_{\rm el}F(k),\qquad
F(k)=
\begin{cases}
3,&0\le k\le3,\\[2mm]
\dfrac{(k+3)^2}{4k},&k>3 .
\end{cases}
$$

Para una constante común a toda la clase se puede sustituir $k$ por $1+\Lambda$ si se permiten núcleos de carga mayor que uno. Si no se permiten, basta $k=0$. La desigualdad más simple $S\le(4+\Lambda)B_{\rm el}$ ya elimina el factor dos de la rama de intercambio del Teorema 4, con la misma elección de $B_{\rm el}=B$ de v5. La versión con $F$ usa además que parte de la energía cinética tiene que ser electrónica.

## Comparación variacional en un solo caso

Para una prueba normalizada de energía $E_++\varepsilon$ con $V=-2T$, sea $d_j=-T_j-z_jU_j$. Es el negativo de la energía eliminada al borrar **solo el núcleo** $j$ y conservar todos los electrones. La traza parcial y la posibilidad de devolver el núcleo al infinito dan $d_j\ge-\varepsilon$; no se presupone que el ion residual esté ligado. De modo análogo, al eliminar un electrón y sumar sobre sus etiquetas,

$$
T_e+2V_{ee}+V_{en}\le N\varepsilon.
$$

Como $\sum_j z_jU_j=2V-(2V_{ee}+V_{en})$, se obtiene

$$
\sum_j d_j=-T_{\rm nuc}-2V+(2V_{ee}+V_{en})
\le 3T+N\varepsilon. \tag{1}
$$

- **Carga uno.** Si se borra el protón insertado, la traza parcial da $S\le d_y+\varepsilon$. Si se borra otro núcleo de carga uno, se cambia en la forma reducida la masa del protón superviviente de $m_p$ a $m_j\ge m_p$. Esto solo reduce la cinética y recupera exactamente la composición inicial tras reetiquetar. Por tanto $S\le d_j+\varepsilon$ también en ese caso; no se necesita borrar un electrón.
- **Cargas mayores.** El intercambio de coordenadas de A.3 y $S\le -T_y-U_y+\varepsilon$ dan
  $$
  z_jS\le d_j+(1+\lambda_j)T_j
  -z_j\left(1+\frac{1-m_p/m_j}{z_j-1}\right)T_y
  -z_j(z_j-1)I_{yj}
  +z_j\left(1+\frac1{z_j-1}\right)\varepsilon .
  $$
  Los dos términos restados son no negativos antes de cambiarles el signo. La contribución de error es, como máximo, $2z_j\varepsilon$.

Así, con $\sum_j z_j=N$, las dos comparaciones se suman directamente, en la misma prueba. La ecuación (1) da

$$
NS\le 3T+\sum_{z_j\ge2}(1+\lambda_j)T_j+3N\varepsilon
\le 3T+kT_{\rm nuc}+3N\varepsilon . \tag{2}
$$

La cota con la suma explícita es más fina si se dispone de información cinética por especie. En todo caso, el orden del argumento es fijar el sistema, pasar a $\varepsilon\to0$ y constatar que la constante resultante no depende de su tamaño.

## Cuánta cinética puede ser nuclear

Por homogeneidad coulombiana, evaluar $sT_e+V$ en una prueba dilatada con factor $1/s$ en la convención de A.2 da $(T_e+V)/s$ evaluado en la prueba original. En particular, para toda $s>0$ vale $sT_e+V\ge -B_{\rm el}N/s$. Se puede integrar la desigualdad de núcleos fijos contra la distribución nuclear aun cuando los electrones estén correlacionados con los núcleos. En términos de los valores esperados, la optimización en $s$ da

$$
-V\le 2\sqrt{B_{\rm el}NT_e}.
$$

En la prueba virializada, $-V=2T$, luego $T_{\rm nuc}\le T-T^2/(B_{\rm el}N)$ y $0\le T\le B_{\rm el}N$. Sustituir en (2) y usar $T/N\to e_+$ da la cota dependiente de la energía. Maximizar $(3+k)u-ku^2$ sobre $0\le u\le1$ da $F(k)$: el máximo cae en $u=1$ para $k\le3$ y en $u=(k+3)/(2k)$ para $k>3$.

## Comparación numérica con A.4

En la desigualdad de Baxter, $A=2Z_{\max}+1$. Si $K$ es la constante cinética de Lieb–Thirring para electrones de espín $1/2$, $r=L/N$ y $x=Aa$ para el radio de corte $a$, la misma integración de A.4 produce

$$
T_e+V\ge -A^2N\big[x^{-1}+cK^{-3/2}r\sqrt{x}\big],
\qquad c=\frac{\pi^2}{2}\left(\frac35\right)^{3/2}.
$$

Para todo $r>0$, el mínimo del corchete en $x>0$ se alcanza en $x=(2K^{3/2}/(cr))^{2/3}$. Por tanto puede tomarse

$$
B_{\rm el}(r)=\frac{3A^2}{K}\left(\frac{cr}{2}\right)^{2/3},
$$

o $B_{\rm el}(1)$ para una cota común, pues $L\le N$. El valor $K_0=\frac{9}{35}(6\pi^2)^{2/3}/(2\,2^{2/3})\simeq1{,}23053$ resulta de aplicar el argumento directo de [Schimmer, §2](https://arxiv.org/html/2203.06051v1#S2) con $f=\mathbf 1_{[0,1]}$: el término $c_f^2$ es el volumen de la bola unidad en momento dividido por $(2\pi)^3$, es decir $1/(6\pi^2)$; el factor final $1/(2\,2^{2/3})$ incluye el prefactor cinético y las dos componentes de espín. Se muestra también el cálculo con $K=1$ para separar las mejoras.

Con los mismos $Z_{\max}=9$, $m_j\le20m_p$ para $z_j\ge2$ y $\Lambda=38$ de A.4, se tiene $k\le39$ y $F(39)=147/13$:

| Estimación | Constante (Ha, aprox.) | Constante (eV, aprox.) |
| --- | ---: | ---: |
| Teorema 4 de v5 | 121 296,00 | 3 300 632 |
| Comparación refinada, mismo $B_{\rm el}=1444$ | 16 328,31 | 444 316 |
| También optimizando el corte, $K=1$ | 13 416,74 | 365 088 |
| Corte optimizado y $K=K_0$ | 10 903,23 | 296 692 |

Los valores tabulados están redondeados; las fórmulas son las cotas. La última cifra es unas **11,1 veces menor** que la de v5. No es una estimación de la mayor energía de inserción observada en química. Para acercarse a esa escala habría que mejorar los controles electrostáticos y cinéticos locales o usar información física adicional; optimizar el corte de Baxter no basta.
