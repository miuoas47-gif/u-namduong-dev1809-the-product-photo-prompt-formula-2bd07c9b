#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "FORMULA: E-commerce studio photo: [PRODUCT material/color/detail], "
    "[POSE], on [SURFACE], [BACKGROUND] backdrop, "
    "[LIGHTING: key/fill/rim], [ANGLE], [LENS], [STYLE]; locks: 1:1, "
    "tack-sharp, true color, legible label, clean reflection, soft contact "
    "shadow, centered, crop margin. Avoid hands, props, clutter, warped "
    "text/logo, duplicates, harsh shadow.\n"
    "EXAMPLE: E-commerce studio photo: matte-sage ceramic mug, embossed "
    "wave, handle right, 3/4 turn, on pale oak, seamless warm-white "
    "backdrop, soft window key left, white fill right, faint rim light, "
    "30\u00b0 high angle, 85mm, Scandinavian catalog; locks: 1:1, tack-sharp, "
    "true color, legible label, clean reflection, soft contact shadow, "
    "centered, crop margin. Avoid hands, props, clutter, warped text/logo, "
    "duplicates, harsh shadow.\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
