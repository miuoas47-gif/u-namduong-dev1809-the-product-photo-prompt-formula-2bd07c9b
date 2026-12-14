#!/usr/bin/env python3
"""Write the product-photo prompt formula entry text."""

import os
from pathlib import Path

ENTRY_TEXT = """FORMULA: Studio photo of [PRODUCT: color+material+detail], centered on [BACKGROUND], [ANGLE], lit by [LIGHTING: key+fill], shot on [LENS: mm+f-stop], [STYLE] style, [SHADOW], true color, sharp throughout, no text, props, hands, or watermark, square crop.
EXAMPLE: Studio photo of matte sage steel bottle with brushed cap, centered on seamless warm-white backdrop, eye-level three-quarter view, lit by big softbox left plus white fill card right and soft rim light, shot on 85mm lens at f/8, clean minimal catalog style, soft shadow below with faint floor reflection, true color, sharp throughout, no text, props, hands, or watermark, square crop.
"""


def output_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    default = Path("/output/entry.txt")
    try:
        default.parent.mkdir(parents=True, exist_ok=True)
        if os.access(default.parent, os.W_OK):
            return default
    except OSError:
        pass
    return Path("./entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")
    print(ENTRY_TEXT, end="")


if __name__ == "__main__":
    main()
