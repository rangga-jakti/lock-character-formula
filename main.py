"""Lock the Character, Lock the Look: a five-step consistency formula.

Step 1 locks an original hero with fixed face, hair, and outfit anchors plus
a reference sheet. Step 2 repeats those anchors verbatim in every shot
prompt with fixed seeds and continuity cuts. Step 3 records voice first and
animates to it. Step 4 finishes with deflicker, inpaint, and loudness
targets. Step 5 lists the fix for each common failure and rejects any shot
that fails a one-second identity check.
"""

import os

ENTRY = """1 LOCK original hero[name/age/build]; anchors face[eyes/brow/nose/marks] hair[cut/part/#hex] outfit[garment/#hex/key prop]. Sheet front/3-4/profile,5 moods,T-pose,flat light=R1 face R2 body R3 outfit. LoRA if supported:20-30 frames+trigger; else R1+R2/shot.
2 SHOT "[trigger+anchors verbatim],[action/expression],[wardrobe/prop],[set/#bg],[lens/angle/move],[key/temp],[style]16:9,24fps" Neg "new face/hair/outfit,extra fingers,morph,flicker,text". Fixed seeds,ref .75-.9,denoise .35-.55,one change/retake. Cut on action; match eyeline/direction/prop hand; start at last clean frame.
3 VOICE licensed/cloned voice[pitch/accent/emotion/145wpm]; record dialogue first,animate to it,2-4s lines,.3s pauses,lip-sync pass. Ambience -28dB,music -18dB duck -6dB,SFX on contact.
4 FINISH sharpest take,deflicker,inpaint hands/face,interpolate if smooth,upscale 2x last,grain 3%,1080p,-14 LUFS.
5 FIX drift:raise ref; swap:restate #hex+prop; flicker:lock seed; lips:shorten+resync. Reject shots failing 1s ID."""


# Write the formula to the output folder the bounty harness provides.
def main():
    assert 1 <= len(ENTRY) <= 1000
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
