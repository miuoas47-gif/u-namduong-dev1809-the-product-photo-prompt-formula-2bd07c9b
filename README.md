# The Product Photo Prompt Formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/miuoas47-gif/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/miuoas47-gif/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A reusable fill-in AI image prompt formula, plus one filled example, for turning any small product into a studio-quality e-commerce photo. The example mirrors the formula slot for slot — product, background, angle, lighting, lens, style, and shadow — so swapping in a new product takes only a word or two per slot.

## Entry text

```text
FORMULA: Studio photo of [PRODUCT: color+material+detail], centered on [BACKGROUND], [ANGLE], lit by [LIGHTING: key+fill], shot on [LENS: mm+f-stop], [STYLE] style, [SHADOW], true color, sharp throughout, no text, props, hands, or watermark, square crop.
EXAMPLE: Studio photo of matte sage steel bottle with brushed cap, centered on seamless warm-white backdrop, eye-level three-quarter view, lit by big softbox left plus white fill card right and soft rim light, shot on 85mm lens at f/8, clean minimal catalog style, soft shadow below with faint floor reflection, true color, sharp throughout, no text, props, hands, or watermark, square crop.
```

## Run

```sh
python3 main.py
```

No arguments needed. The program prints the entry text to stdout and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` if that environment variable is set, otherwise to `/output/entry.txt` if writable, otherwise to `./entry.txt`. Output is deterministic and byte-identical across runs.

Built for [make.fun](https://make.fun/r/6gvkzysc).
