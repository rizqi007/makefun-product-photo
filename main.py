import os

TEMPLATE = (
    "STUDIO PRODUCT PROMPT: [product], [color/material], centered on "
    "[background], [lighting], shot at [camera angle] with [lens], "
    "[style], ultra-detailed, sharp focus, realistic shadows, commercial "
    "e-commerce photography, no text, no watermark, no people, no distortion."
)

EXAMPLE = (
    "EXAMPLE: matte black wireless earbuds case, centered on a seamless "
    "light-gray background, soft diffused studio lighting with gentle side "
    "highlights, three-quarter angle, 85mm lens, minimalist premium style, "
    "ultra-detailed, sharp focus, realistic shadows, commercial e-commerce "
    "photography, no text, no watermark, no people, no distortion."
)


def main():
    entry = TEMPLATE + " " + EXAMPLE
    print(entry)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(entry + "\n")
    except OSError as error:
        print(f"Could not write /output/entry.txt: {error}")


if __name__ == "__main__":
    main()
