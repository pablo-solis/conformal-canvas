"""Conformal Grid Test — visual proof of angle preservation under z^a.

Generates a color-coded grid image (red vertical, blue horizontal lines),
applies z^a for several exponents, and saves the results. If grid lines
curve but still cross at 90 degrees, the transform is conformal.

Usage:
    cd research
    python -m scripts.conformal_grid
"""

from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np

from conformal import conformal_remap


def make_grid_image(
    width: int = 800,
    height: int = 800,
    num_lines: int = 20,
    line_thickness: int = 2,
) -> np.ndarray:
    """Generate a color-coded grid image (graph paper).

    Horizontal lines are blue, vertical lines are red.
    The center axes are drawn thicker for reference.
    """
    img = np.full((height, width, 3), 255, dtype=np.uint8)

    blue = (255, 120, 60)   # BGR — horizontal lines
    red = (60, 60, 255)     # BGR — vertical lines

    # Horizontal lines (blue)
    for i in range(num_lines + 1):
        y = int(round(i * (height - 1) / num_lines))
        t = line_thickness
        cv2.line(img, (0, y), (width - 1, y), blue, t)

    # Vertical lines (red)
    for i in range(num_lines + 1):
        x = int(round(i * (width - 1) / num_lines))
        t = line_thickness
        cv2.line(img, (x, 0), (x, height - 1), red, t)

    # Thicker center axes
    cy, cx = height // 2, width // 2
    cv2.line(img, (0, cy), (width - 1, cy), blue, line_thickness * 2)
    cv2.line(img, (cx, 0), (cx, height - 1), red, line_thickness * 2)

    return img


def main() -> None:
    output_dir = Path(__file__).resolve().parent.parent / "output"
    output_dir.mkdir(exist_ok=True)

    W, H = 800, 800

    exponents = [
        (2.0 + 0j, "a=2"),
        (0.5 + 0j, "a=0.5"),
        (1.0 + 0.5j, "a=1+0.5i"),
        (3.0 + 0j, "a=3"),
        (-1.0 + 0j, "a=-1"),
    ]

    grid_img = make_grid_image(W, H)
    cv2.imwrite(str(output_dir / "grid_input.png"), grid_img)

    results = []
    for a, label in exponents:
        result = conformal_remap(grid_img, a)
        safe_name = label.replace("=", "").replace("+", "p").replace("-", "m")
        cv2.imwrite(str(output_dir / f"grid_{safe_name}.png"), result)
        results.append((result, label))

    # Comparison figure
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    axes = axes.flatten()

    axes[0].imshow(cv2.cvtColor(grid_img, cv2.COLOR_BGR2RGB))
    axes[0].set_title("Input Grid", fontsize=14)
    axes[0].axis("off")

    for i, (result, label) in enumerate(results):
        axes[i + 1].imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
        a_str = label.split("=")[1]
        axes[i + 1].set_title(f"$f(z) = z^{{{a_str}}}$", fontsize=14)
        axes[i + 1].axis("off")

    fig.suptitle("Conformal Grid Test — Angle Preservation", fontsize=18)
    plt.tight_layout()
    plt.savefig(str(output_dir / "conformal_grid_comparison.png"), dpi=150)
    plt.close()

    print(f"Saved {len(results) + 1} images to {output_dir}/")


if __name__ == "__main__":
    main()
