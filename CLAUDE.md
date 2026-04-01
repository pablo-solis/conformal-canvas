# CLAUDE.md — Mathematical Constitution & Engineering Rules

This file governs all implementation decisions in the conformal-canvas project.
Any code that violates these rules must be refactored before merging.

---

## The Mathematical Constitution

### 1. The Inverse Mapping Mandate

**Never use forward mapping or mesh-based deformation.**

All transformations must be implemented as **inverse mappings**: for every output pixel $w$,
compute the source coordinate $z = f^{-1}(w)$ and sample the input image there.

- Forward mapping (iterating over source pixels and writing to output) is forbidden.
- Mesh/grid deformation (warping a mesh of control points) is forbidden.
- The only permitted pattern is: output pixel → inverse transform → sample input.

### 2. Infinite Tiling

The input image is defined on a bounded domain. The engine must treat it as a
**periodic tiling across the entire complex plane**.

- In WebGL: use `GL_REPEAT` wrapping on the input texture.
- In Python: use modular arithmetic to wrap UV coordinates into `[0, 1)` before sampling.

### 3. Holomorphicity

All transformations must be **conformal (angle-preserving)**, i.e., holomorphic (complex-differentiable) everywhere except at isolated singularities.

The **MVP transformation** is the complex power law:

$$f(z) = z^a, \quad a \in \mathbb{C}$$

where $a$ may be any complex number (real and imaginary parts controlled by UI sliders).

### 4. Branch Cuts

Use the **principal branch** for complex powers unless explicitly overridden:

$$\text{Arg}(z) \in (-\pi, \pi]$$

In code: use `atan2(y, x)` (not `atan`) and do not unwrap the angle.

---

## Engineering Rules

### 5. No CPU Loops

Image processing must **never** occur inside nested Python `for` loops or JavaScript loops
over pixel arrays.

| Track | Required approach |
|---|---|
| Python (`/research`) | Vectorized NumPy array operations or `cv2.remap` |
| TypeScript (`/app`) | GLSL fragment shaders running on the GPU |

Any PR that introduces a pixel-level loop will be rejected.

### 6. Consistency — Python is Ground Truth

The `/research` Python implementation is the **reference implementation**.

- The TypeScript/WebGL implementation must produce results that match Python to within
  an acceptable numerical tolerance.
- Before shipping a new transform in `/app`, generate **golden value outputs** in Python
  and verify the WebGL output against them.

---

## Quick Reference

| Rule | Short form |
|---|---|
| Inverse mapping | Output → inverse transform → sample |
| Tiling | `GL_REPEAT` / `frac()` / `mod()` |
| MVP transform | `f(z) = z^a`, `a ∈ ℂ` |
| Branch cut | Principal branch: `Arg(z) ∈ (-π, π]` |
| No loops | NumPy / cv2.remap / GLSL only |
| Ground truth | Python `/research` defines correct output |
