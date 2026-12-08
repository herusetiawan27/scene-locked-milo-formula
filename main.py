# SPDX-License-Identifier: MIT
"""Write the Scene-Locked Milo animation formula to /output/entry.txt."""
import os

ENTRY = """LOCK (verbatim every prompt): Milo, tiny round orange tabby, cream muzzle/chest/paws, 3 forehead stripes, oversized amber eyes, teal scarf, brass rain lantern; soft 3D storybook, indigo rain, warm lantern rim-light, 35mm, shallow depth, no text/other cats.
WORKFLOW: 1) Character sheet (front/side/expressions)+empty street plate as locked image references. 2) Image-to-video (Runway/Kling/Veo): 16:9, 5s, 24fps, fixed seed, reference strength 0.85, motion 3/10, locked/slow push-in camera; extend from last frame. 3) Reject/regenerate any drift in stripes, scarf, proportions, lantern; never morph-cut.
SOUND: same solo-piano motif (D major, 72bpm), constant soft rain, thunder only S3, lantern hum rises with glow, no dialogue, -14 LUFS.
SCENES: S1 rainy street, Milo finds sputtering lantern. S2 puddle reflection steadies as he lifts it. S3 windy alley, scarf flutters, glow shields him. S4 stone bridge, light parts rain. S5 dawn doorstep, rain stops, lantern gold, Milo curls beside it."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
