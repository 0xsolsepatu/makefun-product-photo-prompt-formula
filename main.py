"""Write the product-photo prompt formula entry to /output/entry.txt."""

import os

ENTRY = """FORMULA — swap only [PRODUCT]:
Studio e-commerce photo of [PRODUCT: name, colour, finish], [ANGLE: centred, three-quarter view, eye level, fills 70% of frame], [BACKGROUND: seamless matte warm-white sweep], [LIGHTING: large softbox upper-left, weak fill right, soft contact shadow], [LENS: 85mm, f/8, sharp front-to-back], [STYLE: photorealistic clean premium catalogue, true colour, no props, text or hands].

EXAMPLE:
Studio e-commerce photo of a small ceramic mug in speckled cream glaze, centred, three-quarter view, eye level, fills 70% of frame, seamless matte warm-white sweep, large softbox upper-left, weak fill right, soft contact shadow, 85mm, f/8, sharp front-to-back, photorealistic clean premium catalogue, true colour, no props, text or hands."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
