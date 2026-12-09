"""Milo Lock: the scene-locked animation formula for Milo the Orange Cat
and the Rain Lantern.

Writes the formula as one UTF-8 text to /output/entry.txt (842 chars,
inside the 1-1000 gate). Deterministic: same bytes on every run.
"""

import os

TEXT = (
    "MILO LOCK - paste this header on EVERY scene, unchanged: [Milo: ginger "
    "tabby kitten, round face, pink nose, amber eyes, white chest blaze, "
    "dark-tipped short tail; soft 3D fur, fixed proportions]. "
    "S1 Wet street: Milo shelters under an awning, neon reflections, wide "
    "24mm. "
    "S2 Alley: follows glowing paper lantern, low angle. "
    "S3 Lantern opens: gold glow on fur, close-up. "
    "S4 Glow spreads: Milo sits in lantern light, slow push-in. "
    "SOUND: rain loop -18dB + 220Hz lantern hum under every scene; piano "
    "72bpm, one motif; one meow per scene, no dialogue. "
    "WORKFLOW: storyboard, character sheet, seed 4242 locked, 24fps 9:16 "
    "4K, Topaz upscale, teal-shadow/amber-highlight LUT, QC eye colour + "
    "nose every frame. "
    "TOOLS: Runway, seed 4242, cfg 7; ElevenLabs mix; DaVinci grade. "
    "RULE: a frame breaking the header is regenerated; the header is never "
    "edited."
)


def main():
    # Gate: the sealed scorer accepts 1-1000 UTF-8 chars, not only whitespace.
    assert 1 <= len(TEXT) <= 1000 and TEXT.strip(), "entry.txt gate"
    out_dir = os.environ.get("MILO_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print("wrote %s (%d chars)" % (path, len(TEXT)))


if __name__ == "__main__":
    main()
