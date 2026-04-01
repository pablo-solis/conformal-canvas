# conformal-canvas

Real-time, high-performance image transformations using holomorphic/conformal mappings in the complex plane.

## What it does

Upload an image. Apply a complex function $f(z) = z^a$ where $a \in \mathbb{C}$. Watch the image warp in real time — conformally, meaning local angles are preserved. Circles remain circles (before transformation). The image tiles infinitely across the plane so every output pixel has a source.

## Project Structure

```
conformal-canvas/
├── app/         TypeScript/React — GPU-accelerated rendering via WebGL 2.0/GLSL
├── research/    Python — mathematical prototyping and ground-truth validation
└── docs/
    └── spec.md  Coordinate system and viewport specification
```

### `/app` — Production Web UI

- Vite + React + TypeScript
- Rendering via WebGL 2.0 fragment shaders (no CPU pixel loops)
- Sliders for real and imaginary parts of exponent $a$, and complex scale

### `/research` — Math Prototyping

- Python 3.11+
- NumPy vectorized operations and `cv2.remap`
- Produces golden-value outputs for verifying the WebGL implementation

## Mathematical Approach

All transforms are **inverse mappings**: for each output pixel $w$, compute $z = f^{-1}(w)$
and sample the input image at $z$. Never forward-map.

The MVP transform is the **complex power law**:

$$f(z) = z^a, \quad a \in \mathbb{C}$$

using the principal branch $\text{Arg}(z) \in (-\pi, \pi]$.

See [`CLAUDE.md`](./CLAUDE.md) for the full Mathematical Constitution and Engineering Rules.
See [`docs/spec.md`](./docs/spec.md) for the coordinate system specification.

## Quick Start

### App

```bash
cd app
npm install
npm run dev
```

### Research

```bash
cd research
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
