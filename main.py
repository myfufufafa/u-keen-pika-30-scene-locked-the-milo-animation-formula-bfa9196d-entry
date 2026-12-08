#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes the formula (998 chars, inside the 1-1000 char gate) to
/output/entry.txt. Standard library only, fully deterministic:
every run writes byte-identical output.
"""

import os
from pathlib import Path

ENTRY = """MILO LOCK - scene-by-scene formula.
LOCK (paste verbatim into every scene prompt): Milo, small orange tabby, big green eyes, white chest patch, red scarf; Pixar 3D, soft fur, head:body 1:1.4.
SOUND (one bed, all scenes): rain loop -18dB + lantern hum 220Hz -24dB + piano 72bpm; Milo meows only, no other voices.
LOOK: palette rain-blue #2B4A6F, lantern-amber #FFB347, asphalt #1A1A22; 9:16, 1080p, 24fps, seed 421337; camera slow moves only, no whip pans.
S1 Rain street: wide, Milo shelters under awning, rain streaks, cold blue.
S2 Puddle: low angle, Milo sees lantern glow reflected, blue holds.
S3 Lantern shop: close-up, Milo finds the old lantern, amber flicker.
S4 Lantern lights: slow push-in, Milo lifts lantern, warm rim light, hum swells.
S5 Glow home: wide, lantern glow guides Milo home, amber over blue.
PIPELINE: Pika 2.2 Ingredients (Milo+lantern+umbrella refs) > ElevenLabs voice > CapCut; 10s/scene, motion 5/10; last frame = next first frame; drift = regen, never retweak prompt."""

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip() + "\n"
    # Gate guard: the sealed scorer only judges UTF-8 text of 1-1000 chars.
    assert 1 <= len(text) <= 1000, f"entry out of gate: {len(text)} chars"
    assert text.strip(), "entry must not be only whitespace"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    os.chmod(OUTPUT, 0o644)
    print(f"wrote {OUTPUT}: {len(text)} chars, "
          f"{len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
