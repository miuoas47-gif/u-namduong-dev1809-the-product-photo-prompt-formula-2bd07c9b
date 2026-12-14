# The Product Photo Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![live rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/miuoas47-gif/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![live reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/miuoas47-gif/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

A free [make.fun](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) bounty entry: a reusable product-photo prompt formula, with a worked example, for generating consistent, sellable product imagery with an image model.

## What it does

`main.py` is a small, dependency-free Python program (standard library only). When run, it writes a reusable product-photo prompt formula plus a concrete example to `entry.txt` inside the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable (falling back to the current directory when that variable is not set).

The formula breaks a good product-photo prompt into its reusable parts — subject and materials, setting and surface, lighting, camera angle and lens feel, composition and negative space, color palette, and style/quality cues — so you can swap in any product and get a coherent, on-brand shot brief every time, instead of starting from a blank prompt. The included example shows the formula filled in end to end, ready to copy, adapt, and paste into your image tool of choice.

## Run it

Requires Python 3. No third-party packages.

```bash
# Write entry.txt to a chosen output directory
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt

# Or simply run it in place
python3 main.py
cat entry.txt
```

## Entry details

- Bounty: [The Product Photo Prompt Formula](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
- Entry file: `main.py`
- Output: `$MAKEFUN_OUTPUT_DIR/entry.txt`

New to make.fun? Join with this referral link: https://make.fun/r/6gvkzysc

## License

MIT. See `LICENSE` in this repository. You are free to use, copy, modify, and share this entry, with attribution appreciated.
