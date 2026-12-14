"""Write one reusable AI-video character-consistency formula (<=1000 chars)."""
import os

ENTRY = """1 ANCHOR Milo(orig):3-head round face,teal bob+amber clip,3 L-freckles,mustard hoodie/navy shorts/red shoes;CHAR_v1:front/side/back,6expr/4poses,hands/props.
2 SHOT swap[]:'[anchors],[action/emotion],[place/time],[WS/MS/CU,lens,move],[light],flat2D,same palette NEG extra fingers,new hair/outfit,text,morph face';1action/3-5s.
3 LOCK same model/seed;sheet+char-adapter.75-.9;LoRA:20-30 captioned,milochar,w.7;log wardrobe/props/bg;last→next first frame;cut on action,match eyeline/direction;dissolve=time-skip.
4 SOUND 1 cloned/licensed voice,warm alto,145wpm,fixed pitch/energy;1 session,≤12w/shot,.3s pauses;lip-sync final audio,check plosives/vowels;-14/-18duck6/-28LUFS dialogue/music/ambience;SFX=hits(steps/door).
5 QC gen720p,deflicker/denoise,inpaint face/hands from ref,interpolate24fps,upscale2x last;export1080p,H264 16Mbps,-14LUFS,TP-1dB.
6 FIX drift↑ref/LoRA↓motion;outfit repeat anchors+NEG;flicker↓CFG/motion;lips shorten+redo audio;bg reuse plate/seed;reject non-ID thumbnails."""


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
