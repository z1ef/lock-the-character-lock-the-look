#!/usr/bin/env python3
"""Lock the Character, Lock the Look - make.fun entry.

Writes one reusable AI video formula (992 chars, gate cap 1000) for a
short animated story that keeps the same original character
recognizable across scenes, shots, expressions and poses with a
constant voice. The formula is dense numbered rules with exact
defaults: a locked character sheet and identity anchors, a shot
prompt template with a negative prompt, continuity locks (seed,
reference/adapter, first-frame chaining, wardrobe/prop/background),
a sound block (one voice preset, dialogue-first timing, lip-sync
checks, dB levels), QC/export settings, and a fix checklist.

program/v1 file channel: the grader runs this with stdin closed and
reads /output/entry.txt. This program never reads stdin; it writes
exactly the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). It never chmods, removes, or renames the output
directory itself - the grader runs as uid 65534 with a root-owned
/output mount, where touching the directory would fail.
"""

import os

FORMULA = (
    "LOCK-LOOK (swap [] only):\n"
    "1 SHEET(original char): front/3-4/profile/back+6 expr+4 poses, "
    "neutral/plain bg. Anchors: face/eyes/brows/nose/mouth, hair+hex, "
    "outfit+hex, skin hex, head:body, mark/prop. CHAR_REF v1: "
    "crop/reuse, never regen.\n"
    "2 SHOT: '[anchors],[action+expr],[ECU/CU/MS/WS],[cam move],"
    "[place+time],[light dir/temp],[style],16:9' NEG:'new face,"
    "hair/outfit change,extra fingers,text,blur'\n"
    "3 LOCK: same model/ver/seed; CHAR_REF ref/LoRA/adapter .7-.9 ID "
    "high; 1st frame=prev last; wardrobe/prop/bg locked/scene; "
    "retake=1 change.\n"
    "4 SOUND: 1 voice age/pitch/accent/~150wpm 1 preset; dialogue "
    "first; <=12w/shot .3s gaps; lips shut b/m/p; voice0 amb-18 "
    "music-24 ducked SFX@action frame.\n"
    "5 QC: pass=face/hair/outfit match thumbnail; flicker:lock seed,"
    "less motion,deflicker,redo bad frames; upscale2x post-edit; "
    "24/30fps if smooth; 1080p H264 CRF18 AAC48k -14LUFS.\n"
    "6 FIX CHECK: drift:ref up+anchors+CU; hands:crop/hide; "
    "voice:re-render all 1 preset; flicker:3-5s shots; lip:shift "
    "audio +-2f.\n"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(FORMULA)
    except OSError:
        # Fallback for local runs without a writable /output mount.
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(FORMULA)


if __name__ == "__main__":
    main()
