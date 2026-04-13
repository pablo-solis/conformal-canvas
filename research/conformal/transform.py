"""Principal-branch complex power transform: z^a."""

import numpy as np


def power_transform(z: np.ndarray, a: complex) -> np.ndarray:
    """Compute z^a using the principal branch.

    z^a = exp(a * Log(z)) where Log(z) = ln|z| + i*Arg(z)
    and Arg(z) = atan2(y, x) in (-pi, pi].

    Pixels at z=0 are set to 0+0j after the transform.
    """
    r = np.abs(z)
    theta = np.angle(z)  # atan2, principal branch

    at_origin = r == 0.0

    # Avoid log(0) warning — will be masked out
    r_safe = np.where(at_origin, 1.0, r)
    log_z = np.log(r_safe) + 1j * theta

    w = np.exp(a * log_z)
    w[at_origin] = 0.0 + 0.0j
    return w


def inverse_power_transform(w: np.ndarray, a: complex) -> np.ndarray:
    """Compute f^{-1}(w) = w^{1/a} where f(z) = z^a.

    This is the inverse mapping: for each output pixel w, find the
    source coordinate z in the input image.
    """
    if a == 0:
        raise ValueError("Exponent a must be nonzero for inverse transform")
    return power_transform(w, 1.0 / a)
