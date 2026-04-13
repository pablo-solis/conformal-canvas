"""UV tiling, cv2.remap integration, and top-level conformal_remap."""

import numpy as np
import cv2

from .coords import build_complex_grid, get_viewport_extents
from .transform import inverse_power_transform


def complex_to_uv(
    z: np.ndarray, x_max: float, y_max: float
) -> tuple[np.ndarray, np.ndarray]:
    """Map complex coordinates to UV in [0, 1) with periodic tiling.

    u = (Re(z) / (2 * x_max) + 0.5) % 1.0
    v = (0.5 - Im(z) / (2 * y_max)) % 1.0

    inf/nan values are replaced with 0.5 (maps to image center).
    """
    u = (z.real / (2.0 * x_max) + 0.5) % 1.0
    v = (0.5 - z.imag / (2.0 * y_max)) % 1.0

    bad = ~np.isfinite(u) | ~np.isfinite(v)
    u[bad] = 0.5
    v[bad] = 0.5

    return u.astype(np.float32), v.astype(np.float32)


def apply_remap(source_img: np.ndarray, u: np.ndarray, v: np.ndarray) -> np.ndarray:
    """Sample source_img at UV coordinates using cv2.remap.

    Converts UV in [0,1) to pixel coordinates, then uses bilinear
    interpolation with BORDER_WRAP for tiling safety.
    """
    H_src, W_src = source_img.shape[:2]

    map_x = u * W_src
    map_y = v * H_src

    return cv2.remap(
        source_img,
        map_x,
        map_y,
        interpolation=cv2.INTER_LINEAR,
        borderMode=cv2.BORDER_WRAP,
    )


def conformal_remap(
    source_img: np.ndarray,
    a: complex,
    output_size: tuple[int, int] | None = None,
) -> np.ndarray:
    """Apply the conformal transform f(z) = z^a to source_img.

    Steps (inverse mapping mandate):
      1. Build the complex grid for the output plane.
      2. Compute z = w^{1/a} for each output pixel w.
      3. Convert z to UV with periodic tiling.
      4. Sample source_img at those UVs via cv2.remap.
    """
    H_src, W_src = source_img.shape[:2]

    if output_size is not None:
        W_out, H_out = output_size
    else:
        W_out, H_out = W_src, H_src

    x_max, y_max = get_viewport_extents(W_out, H_out)
    w_grid = build_complex_grid(W_out, H_out)
    z = inverse_power_transform(w_grid, a)
    u, v = complex_to_uv(z, x_max, y_max)
    return apply_remap(source_img, u, v)
