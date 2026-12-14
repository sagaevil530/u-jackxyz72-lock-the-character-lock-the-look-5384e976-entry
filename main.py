"""Write one reusable AI-video formula that locks character, voice and finish."""
import os

LINES = [
    "LOCK LOOK:swap[],keep defaults",
    "1 REF:[Nia,9,face:amber eyes,teal bob+star clip,mustard hoodie,indigo shorts,red shoes,4-head body] front/side/back/¾,smile/frown/surprise/run/point;hero=REF,freeze palette/outfit.",
    "2 SHOT:'[anchors verbatim],[action/expression],[place/props],[WS/MS/CU,lens,move],[light],flat2D' NEG:'new face/hair/outfit,extra fingers,text,morph,flicker'.",
    "3 LOCK:fix model/seed;REF image-to-video.7 or LoRA/adapter.8,never text-only;lock wardrobe/props/bg;last frame=next first,match-cut;1 change/retry.",
    "4 SOUND:1 voice clone[bright alto,150wpm],same TTS/seed,-14LUFS;≤12w/5s,.3s pause;voice first,lip-sync stressed vowels;ambience-28dB,music-22dB,duck,SFX=hits.",
    "5 FINISH:720p,pick stable face/hands;deflicker/temporal denoise,inpaint/re-gen drift;24→48fps pans only;2×upscale last;export1080p H.264 12Mb/s,AAC192k,captions.",
    "6 FIX:drift→↑REF/LoRA,↓motion;swap→repeat anchors/seed;lips→shorten/re-sync;flicker→↓CFG;bg→reuse plate/last frame.Reject if 1st/mid/last face/outfit differ.",
]


def main() -> None:
    text = "\n".join(LINES)
    assert 1 <= len(text) <= 1000, len(text)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
