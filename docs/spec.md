# Coordinate System Specification

This document defines the canonical mapping between pixel space and the complex plane
used by both the Python and TypeScript tracks.

---

## Origin

The **center of the image** maps to $0 + 0i$.

---

## Aspect Ratio

$$R = \frac{\text{width}}{\text{height}}$$

---

## Default Viewport (Aspect-Ratio-Aware)

The viewport is defined so that **equal pixel distances map to equal distances in $\mathbb{C}$**,
ensuring that a circle in the input image remains a perfect circle in the complex plane
before any transformation is applied.

| Case | Real axis | Imaginary axis |
|---|---|---|
| Landscape ($R > 1$) | $\text{Re} \in [-3R,\ 3R]$ | $\text{Im} \in [-3,\ 3]$ |
| Portrait ($R < 1$) | $\text{Re} \in [-3,\ 3]$ | $\text{Im} \in [-3/R,\ 3/R]$ |
| Square ($R = 1$) | $\text{Re} \in [-3,\ 3]$ | $\text{Im} \in [-3,\ 3]$ |

In all cases the **shorter image dimension** maps to the range $[-3, 3]$.

---

## Pixel-to-Complex Mapping

For an image of width $W$ and height $H$, pixel $(p_x, p_y)$ (zero-indexed, top-left origin) maps to $z = x + iy$ as follows:

$$x = x_{\max} \cdot \left(\frac{2 p_x}{W} - 1\right)$$

$$y = y_{\max} \cdot \left(1 - \frac{2 p_y}{H}\right)$$

where:

$$x_{\max} = \begin{cases} 3R & \text{if } R \geq 1 \\ 3 & \text{if } R < 1 \end{cases}$$

$$y_{\max} = \begin{cases} 3 & \text{if } R \geq 1 \\ 3/R & \text{if } R < 1 \end{cases}$$

---

## Axis Orientation

- **Real axis** — horizontal; right is positive.
- **Imaginary axis** — vertical; **up is positive** (so $p_y$ is inverted in the formula above).

---

## Tiling

The input image is defined on the normalized domain $[-0.5, 0.5] \times [-0.5i, 0.5i]$
(i.e., UV coordinates in $[0, 1)$).

To tile the image across all of $\mathbb{C}$, wrap UV coordinates using modular arithmetic
before sampling:

**Python:**
```python
u = (x / (2 * x_max) + 0.5) % 1.0
v = (0.5 - y / (2 * y_max)) % 1.0
```

**GLSL:**
```glsl
vec2 uv = fract(vec2(x / (2.0 * x_max) + 0.5, 0.5 - y / (2.0 * y_max)));
```

Or equivalently, set the texture sampler to `GL_REPEAT` and pass unnormalized UV coordinates.

---

## Summary

| Parameter | Value |
|---|---|
| Origin | Center of image = $0 + 0i$ |
| Shorter-dimension half-extent | $3$ |
| Branch cut convention | Principal branch: $\text{Arg}(z) \in (-\pi, \pi]$ |
| Tiling | Modular / `GL_REPEAT` |
