# research

Python prototyping track for conformal-canvas. This is the **ground truth** implementation.
All mathematical transforms here must be verified before porting to the TypeScript/WebGL track.

## Setup

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Running the Conformal Grid Test

```bash
python -m scripts.conformal_grid
```

Output images are saved to `output/` (gitignored).

## Rules

- No nested `for` loops over pixel arrays.
- Use vectorized NumPy operations or `cv2.remap` for all image processing.
- See `CLAUDE.md` at the repo root for the full Mathematical Constitution.
