import os
import platform
import sys

import psutil
from threadpoolctl import threadpool_info

from _common import ROOT


def main():
    import numpy as np
    import scipy

    physical = psutil.cpu_count(logical=False)
    logical = psutil.cpu_count(logical=True)
    vm = psutil.virtual_memory()
    print(f"OS: {platform.platform()}")
    print(f"Python: {sys.version.split()[0]}")
    print(f"Processor: {platform.processor() or platform.machine()}")
    print(f"CPU cores: {physical} physical, {logical} logical")
    print(f"RAM available: {vm.available / 2**30:.2f} GiB")
    print(f"NumPy: {np.__version__}; SciPy: {scipy.__version__}")
    print(f"BLAS/thread pools: {threadpool_info()}")
    print(
        "Thread environment: "
        + ", ".join(
            f"{name}={os.environ.get(name, 'unset')}"
            for name in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS")
        )
    )
    print(f"Project: {ROOT}")


if __name__ == "__main__":
    main()
