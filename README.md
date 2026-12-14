# The Product Photo Prompt Formula

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Genre: prompt engineering](https://img.shields.io/badge/genre-prompt--engineering-purple)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable fill-in prompt formula plus one filled example that turns any
small product into a studio-quality e-commerce photo.

## How it works

Every photographic decision is locked in a labelled slot with a sensible
default, so the seller never has to guess:

- **PRODUCT** — the only slot to swap: name, colour, finish.
- **ANGLE** — centred, three-quarter view, eye level, fills 70% of the frame.
- **BACKGROUND** — seamless matte warm-white sweep.
- **LIGHTING** — large softbox upper-left, weak fill right, soft contact shadow.
- **LENS** — 85mm, f/8, sharp front-to-back.
- **STYLE** — photorealistic clean premium catalogue, true colour, no props,
  text or hands.

## How to use

1. Run `python3 main.py`; it writes the entry to `/output/entry.txt`
   (falling back to `./output/entry.txt` when `/output` is unavailable).
2. Copy the FORMULA, replace `[PRODUCT: ...]` with your product, and drop the
   slot labels — or paste the EXAMPLE and swap just the product phrase.
3. Paste into any image tool. A new product needs only that one phrase
   changed; angle, background, lighting, lens and style stay locked.

## Example

The filled example resolves every slot for a small ceramic mug in speckled
cream glaze — a scene that could be shot exactly as written, and proof that
only the product phrase differs from the formula.

## License

MIT — see [LICENSE](LICENSE).
