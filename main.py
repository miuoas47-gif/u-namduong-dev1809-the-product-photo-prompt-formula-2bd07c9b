#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to entry.txt.

Design: every photographic decision is a bracketed slot carrying a
working default (product, pose, surface, background, lighting, angle,
lens, style), so a seller swaps only [PRODUCT] and pastes; fixed locks
(square 1:1, 80% frame fill, centered, sharp, true-color, soft shadow,
photoreal 4K) plus a negative list (no hands/text/logos/clutter/glare/
warped edges) prevent the usual AI product-photo failures. The filled
example mirrors the template slot-for-slot in the same order, resolving
each default into a shootable scene (matte sage ceramic mug). Output is
a constant string, so runs are byte-identical.
"""
import os
from pathlib import Path

ENTRY = """FORMULA (swap [PRODUCT] only; defaults work): Studio e-commerce photo of [PRODUCT:material+color], [POSE:show key feature], on [SURFACE:pale oak], seamless [BACKGROUND:warm-white] backdrop, [LIGHTING:diffused left window+softbox fill], [ANGLE:eye-level three-quarter], [LENS:85mm f/8], [STYLE:minimalist], square 1:1, fills 80% frame, centered, sharp, true-color, soft shadow, photoreal 4K; no hands/text/logos/clutter/glare/warped edges.
EXAMPLE: Studio e-commerce photo of matte sage ceramic mug, handle right at 45°, on pale oak, seamless warm-white backdrop, diffused left window+softbox fill, eye-level three-quarter, 85mm f/8, minimalist, square 1:1, fills 80% frame, centered, sharp, true-color, soft shadow, photoreal 4K; no hands/text/logos/clutter/glare/warped edges.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
