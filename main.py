#!/usr/bin/env python3
"""Entry for make.fun bounty: Lock the Character, Lock the Look.

Writes the character-consistency formula to /output/entry.txt.
"""
import os

ENTRY = (
    "LOCK+MEASURE: Train LoRA on 18 refs (front/3-4/profile, smile/shout, sit/run, hands), token VELA9; freeze scar left brow, black bob, red clip right, teal hoodie #0E7C7B, head:body 1:4.5; hero frame = standard, never swapped. Shot: 'VELA9, [action], [expression], [camera], [light], [style]' + negative 'new face, hair change, extra fingers'. LoRA 0.75, ref 0.65, CFG 6.5, seed 4217; anchors never change. Gate first/mid/last vs hero by face embedding: cosine 0.80+ pass, 0.70-0.79 wide only, below 0.70 reject seed+1, one variable; wrong clip/colour/hands: reject anyway; never inpaint face. 3 rejects: LoRA 0.85; 6: simplify action. Voice first: one 48kHz profile, 145wpm, -16 LUFS; shots cut to dialogue, M/B/P closures +/-1 frame, SFX on visible hits, music/ambience -24/-30 LUFS. Locked background plate/place. Finish: upscale 2x, 1080x1920, interp 24fps, deflicker, re-run gate, H.264 16Mbps. Log seed/score; reuse via new action/camera/place. Stiff: ref 0.5; flicker: lock seed/shot."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Guard: read the entry back and refuse anything outside the gate.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match the intended formula"
    assert 1 <= len(written) <= 1000, "entry must be 1-1000 characters"
    assert "VELA9" in written and "cosine 0.80+" in written, "identity lock missing"


if __name__ == "__main__":
    main()
