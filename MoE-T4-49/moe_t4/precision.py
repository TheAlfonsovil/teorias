"""Small precision helpers for CPU emulation of IEEE bfloat16 rounding."""

import numpy as np


def round_to_bf16(values: np.ndarray) -> np.ndarray:
    """Round float32 values to bfloat16 (round-to-nearest, ties-to-even)."""
    values = np.asarray(values, dtype=np.float32)
    bits = values.view(np.uint32)
    tie_to_even = (bits >> 16) & 1
    rounded = bits + np.uint32(0x7FFF) + tie_to_even
    return (rounded & np.uint32(0xFFFF0000)).view(np.float32)
