"""Write the Sable Lock reusable AI-video formula to entry.txt.

Python standard library only. The output directory comes from
MAKEFUN_OUTPUT_DIR and defaults to /output, as the grader expects.
"""

import os

LINES = [
    "SABLE LOCK (original clay otter postman): swap [slots].",
    "1 SHEET front/3-4/profile/back, 6 expr/4 poses. Anchors: round face, "
    "cream muzzle, notched left ear, copper fringe, teal hat, mustard "
    "scarf, rust satchel; head:body 1:2.5.",
    "2 SHOT '[anchors], [action], [place], [camera MCU push], "
    "[light warm key left], style clay stop-motion, 16:9.' "
    "Negative: redesign, extra limbs, morphing clothes, text.",
    "3 HOLD seed 4177; sheet=ref (0.8) each shot; LoRA/adapter 0.75 if "
    "supported else refs; same wardrobe/props/bg; last frame=next first, "
    "match direction, cut on action.",
    "4 SOUND one voice clone/profile (young, bright); record first, "
    "<=12 words/5s, 0.3s pauses; viseme lip-sync to waveform, shut m/b/p; "
    "ambience -30dB, music -18dB under speech, SFX on action only.",
    "5 QC fail ear/hat/scarf drift; inpaint face/hands, deflicker, "
    "interp 12>24fps, upscale 2x last; export 1080p24 H.264, sRGB, "
    "-14 LUFS.",
    "6 FIX drift=more ref/less motion; flicker=lock seed/light; "
    "lips=shorten/re-time; muddy=cut music.",
]


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = "\n".join(LINES) + "\n"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
