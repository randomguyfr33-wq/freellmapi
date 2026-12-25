#!/usr/bin/env python3
"""Record with one of the user's saved voices (voices.json).

    speak.py KAI script.txt out.wav          speak.py "ZACH D" script.txt out.wav          speak.py --list

ZACH D also reads script_acted.txt beside the script if it exists (see the documentary-voice skill).
Needs ELEVENLABS_API_KEY and ffmpeg; ZACH D also needs numpy and praat-parselmouth. It never swaps in another voice.
"""
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
VOICES = json.load(open(os.path.join(HERE, "voices.json"), encoding="utf8"))


def plain(v, text, key):
    body = dict(text=text, model_id=v["model"], voice_settings=dict(
        stability=v["stability"], similarity_boost=v["similarity_boost"], speed=v["speed"]))
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/" + v["voice_id"], data=json.dumps(body).encode(),
                                 headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
    try:
        return urllib.request.urlopen(req, timeout=300).read()
    except urllib.error.HTTPError as e:
        sys.exit("ElevenLabs said no (HTTP %d): %s" % (e.code, e.read()[:300].decode("utf8", "replace")))


def main(a):
    if a == ["--list"]:
        for n, v in VOICES.items():
            print("%-8s %s, for %s" % (n, v["voice"], v["for"]))
        return
    if len(a) != 3 or a[0].upper() not in VOICES:
        sys.exit(__doc__)
    v, script, out = VOICES[a[0].upper()], a[1], a[2]
    key = os.environ.get("ELEVENLABS_API_KEY") or sys.exit("no ELEVENLABS_API_KEY")
    text = open(script, encoding="utf8").read().strip()
    if v["delivery"] == "documentary":
        sys.path.insert(0, os.path.join(HERE, "..", "documentary-voice"))
        import documentary
        folder = os.path.dirname(os.path.abspath(out))
        made = documentary.make(text, v["voice_id"], key, os.path.dirname(os.path.abspath(script)), folder)
        os.replace(made, out)
    else:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", "pipe:0", "-ac", "1", "-ar", "48000", out],
                       input=plain(v, text, key), check=True)
    print("%s -> %s" % (a[0].upper(), out))


if __name__ == "__main__":
    main(sys.argv[1:])
