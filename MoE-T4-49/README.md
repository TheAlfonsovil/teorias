# MoE-T4-49

Base CPU-first para validar una multiplicación bilineal 4x4 de rango 49 y
estudiar su aplicación a GEMM agrupadas de MoE. El proyecto no presupone CUDA,
no descarga modelos y limita a 2 GiB la memoria de trabajo de sus experimentos.

## Estado actual

Se ha incorporado la candidata 4 del archivo oficial AlphaTensor de 14.236
factorizaciones de rango 49. El origen, commit, licencia y hashes están
registrados en [FACTORIZATION.md](FACTORIZATION.md). Las dos convenciones
(tensor simetrizado original y salida convencional `AB`) se validan con
aritmética entera exacta. La identidad matemática está verificada; esto no
demuestra una mejora de rendimiento.

El simulador analítico sí funciona sin una factorización. Sus resultados son
estimaciones de un modelo, no mediciones de GPU, ASIC ni consumo eléctrico.
Este proyecto no afirma haber validado CUDA ni haber superado a una GPU.

El diseño provisional del primer cluster, su presupuesto de SRAM, calendario
de datos y modelo de ciclos están reunidos en
[DESIGN_CLOSURE_REPORT.md](DESIGN_CLOSURE_REPORT.md) y
[architecture/architecture_spec.yaml](architecture/architecture_spec.yaml).
No existe todavía RTL ni validación FPGA; los ciclos y el rendimiento de ese
cluster son estimaciones analíticas.

## Entorno

Requiere Python 3.10+ y dependencias CPU:

```powershell
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

No instala CUDA, PyTorch, Triton ni pesos de modelos. Los comandos se ejecutan
desde esta carpeta.

## Comandos

```powershell
python scripts/check_environment.py
python scripts/validate_factorization.py
python scripts/import_alphatensor_factorization.py
python scripts/validate_correctness.py --device cpu --cases 20
python scripts/benchmark_moe.py --device cpu --max-ram-gb 2
python scripts/simulate_architecture.py --config configs/default.yaml
python architecture/timing_model.py
python scripts/generate_report.py
python -m pytest
```

`import_alphatensor_factorization.py` descarga el archivo oficial fijado a un
commit, verifica su SHA-256 sin habilitar pickle, evalúa las 14.236 candidatas
y genera tanto el JSON seleccionado como
`results/alphatensor_candidate_metrics.csv`. Puede recibir `--archive` para
usar una copia local. `validate_factorization.py` comprueba el contenido
incluido. El benchmark de dimensiones reales se ejecuta secuencialmente y
guarda cada fila en `results/benchmark.jsonl`.

## Formato de la factorización

El archivo de datos contiene las tres matrices originales `[16,49]` y las
matrices convertidas (`U,V: [49,16]`, `W: [16,49]`), junto con metadatos de
procedencia. El verificador comprueba coeficiente por coeficiente el tensor
simetrizado AlphaTensor y el tensor convencional `AB`; no usa tolerancias
flotantes.

## Alcance de las medidas

- La comprobación algebraica es exacta.
- La conversión transpone U y V y permuta las filas de W de `k*4+i` a `i*4+k`.
- La factorización seleccionada y el criterio de búsqueda se documentan en
  [FACTORIZATION.md](FACTORIZATION.md).
- La simulación y los benchmarks CPU usan FP32 y NumPy/BLAS.
- El límite de RAM es configurable; el programa avisa desde 1 GiB y se detiene
  al superar el presupuesto antes de asignar el siguiente conjunto de buffers.
- `scripts/simulate_architecture.py` aplica un modelo Roofline idealizado;
  `architecture/timing_model.py` modela ciclos para el cluster SC1. Ninguno
  mide potencia ni energía física.
- No se asume que el rango 49 gane: 49 productos de bloque pueden costar más
  que la GEMM convencional; solo una comparación medida puede responderlo.

## Estructura

- `moe_t4/factorization.py`: carga y verificación algebraica exacta.
- `moe_t4/cpu.py`: ejecución FP32 por teselas, sin matrices transformadas
  completas.
- `moe_t4/architecture.py`: estimaciones de tráfico, operaciones y Roofline.
- `architecture/`: especificación SC1, diagrama, datapath, calendario de
  memoria y modelo de ciclos.
- `scripts/`: comandos CLI reproducibles.
- `tests/`: pruebas unitarias pequeñas, incluida la identidad y el modelo de
  ciclos de la factorización seleccionada; no equivalen a validar hardware.
