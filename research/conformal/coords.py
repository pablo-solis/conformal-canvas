"""Complex coordinate grid construction following docs/spec.md."""

import numpy as np


def get_viewport_extents(W: int, H: int) -> tuple[float, float]:
    """Return (x_max, y_max) for the aspect-ratio-aware viewport.

    The shorter image dimension always maps to [-3, 3].
    """
    R = W / H
    if R >= 1:
        x_max = 3.0 * R
        y_max = 3.0
    else:
        x_max = 3.0
        y_max = 3.0 / R
    return x_max, y_max


def build_complex_grid(W: int, H: int) -> np.ndarray:
    """Build a (H, W) array of complex128 mapping each pixel to the complex plane.

    Pixel (px, py) with zero-indexed top-left origin maps to z = x + iy where:
        x = x_max * (2*px/W - 1)
        y = y_max * (1 - 2*py/H)
    """
    x_max, y_max = get_viewport_extents(W, H)

    px = np.arange(W, dtype=np.float64)
    py = np.arange(H, dtype=np.float64)

    x = x_max * (2.0 * px / W - 1.0)
    y = y_max * (1.0 - 2.0 * py / H)

    x_grid, y_grid = np.meshgrid(x, y)
    return x_grid + 1j * y_grid
