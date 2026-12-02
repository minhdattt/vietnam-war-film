#!/usr/bin/env python3
"""Voice every line of script.json with Microsoft Edge TTS (free, no account, no key) and write the
per-line clips that build_narration.py joins into audio/narration.m4a.

  pip install edge-tts
  python3 tts_edgetts.py --project films/vietnam-war
  python3 tts_edgetts.py --project films/vietnam-war --voice vi-VN-HoaiMyNeural --rate -5%

This replaces the scratch voice of tts_say.py: espeak-ng's Vietnamese is barely intelligible, edge-tts
sounds like a person. Each line is synthesised on its own, so nothing has to be cut and split_takes.py
is skipped. It writes exactly what build_narration.py reads:

  audio/lines/seg<id>.wav    one clip per narration line
  audio/segments.json        id, scene, caption, vo and gap_after for each line

Voices: vi-VN-NamMinhNeural (male), vi-VN-HoaiMyNeural (female). Other languages work the same way
with their own voice name (en-US-GuyNeural and so on); `edge-tts --list-voices` prints them all.
"""
import argparse
import asyncio
import json
import pathlib
import subprocess
import sys


async def speak(text, voice, rate, out):
    import edge_tts
    await edge_tts.Communicate(text, voice, rate=rate).save(str(out))


def synth(text, voice, rate, out, tries=3):
    for n in range(tries):
        try:
            asyncio.run(speak(text, voice, rate, out))
            return
        except Exception as e:                      # the service drops a connection now and then
            if n == tries - 1:
                sys.exit(f"edge-tts failed on {text[:40]!r}: {e}")
            asyncio.run(asyncio.sleep(2 * (n + 1)))


def to_wav(src, dst):
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-ar", "48000", "-ac", "1", str(dst)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ffmpeg failed for {src}:\n{r.stderr[-1200:]}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", required=True)
    ap.add_argument("--voice", default="vi-VN-NamMinhNeural")
    ap.add_argument("--rate", default="+0%", help="edge-tts rate, e.g. -5% or +10%")
    ap.add_argument("--gap", type=float, default=0.45, help="silence after a line (s)")
    ap.add_argument("--take-gap", type=float, default=1.0, help="silence after the last line of a take (s)")
    ap.add_argument("--only", default="", help="comma-separated line ids to re-record")
    a = ap.parse_args()

    proj = pathlib.Path(a.project)
    script = json.loads((proj / "script.json").read_text())
    adir = proj / "audio"
    lines, tmp = adir / "lines", adir / "edge"
    lines.mkdir(parents=True, exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)
    only = {int(x) for x in a.only.split(",") if x.strip()}

    segments = []
    for take in script["takes"]:
        for i, line in enumerate(take["lines"]):
            i_line = line["id"]
            last = i == len(take["lines"]) - 1
            segments.append({"id": i_line, "scene": take["take"], "caption": line["text"], "vo": line["spoken"],
                             "gap_after": line.get("gap_after", a.take_gap if last else a.gap)})
            if only and i_line not in only:
                continue
            mp3, wav = tmp / f"seg{i_line:02d}.mp3", lines / f"seg{i_line:02d}.wav"
            synth(line["spoken"], a.voice, a.rate, mp3)
            to_wav(mp3, wav)
            print(f"{i_line:>3}  {line['spoken'][:72]}")

    (adir / "segments.json").write_text(json.dumps({"segments": segments}, indent=1))
    print(f"{len(segments)} lines -> audio/segments.json + audio/lines/ ({a.voice})")


if __name__ == "__main__":
    main()
