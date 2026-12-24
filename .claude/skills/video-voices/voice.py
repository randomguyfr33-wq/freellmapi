#!/usr/bin/env python3
"""Record narration with the right ElevenLabs voice for each kind of video.

  voice.py what-if lines.json voice/          one WAV per line: voice/<id>.wav
  voice.py in-this-town lines.json voice/     lines may set "role": "mom" or "unknown"
  voice.py what-if --say "Text" out.wav       a single line

lines.json is a list of {"id", "text"} with optional "role", "pitch" (semitones) and "tempo".
Kokoro's "voice" and "speed" keys are ignored, so its line files work as they are. Lines that have not changed are not recorded again.
Needs ELEVENLABS_API_KEY and ffmpeg. If ElevenLabs fails it stops; it never swaps in another voice.
"""
import hashlib, json, os, pathlib, subprocess, sys, threading, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

V2, V3 = 'eleven_multilingual_v2', 'eleven_v3'
# pitch is in semitones; tempo is applied after recording, so 1.0 is the voice's own pace
PRESETS = {
    'what-if': {
        'narrator': dict(name='Liam', id='TX3LPaxmHKxFdv7VOQHJ', model=V2, stability=.40, style=.35, pitch=1, tempo=1.0),
    },
    'in-this-town': {
        'narrator': dict(name='Adam', id='pNInz6obpgDQGcFmaJgB', model=V2, stability=.45, style=.30, pitch=0, tempo=1.0),
        'mom': dict(name='Serena', id='pMsXgVXv3BLzUgSXRplE', model=V3, stability=.50, style=0, pitch=0, tempo=1.0),
        'unknown': dict(name='Daniel, whispered', id='onwK4e9ZLuTAKqWW03F9', model=V3, stability=.50, style=0, pitch=0, tempo=1.0, tag='[whispers] '),
    },
}


def request(voice, text, before='', after=''):
    body = {'text': voice.get('tag', '') + text, 'model_id': voice['model'], 'seed': 7,
            'voice_settings': {'stability': voice['stability'], 'similarity_boost': .75, 'style': voice['style']}}
    if voice['model'] != V3:  # v3 rejects the surrounding lines
        body.update(previous_text=before, next_text=after)
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice['id']}?output_format=mp3_44100_128",
        data=json.dumps(body).encode(),
        headers={'xi-api-key': os.environ.get('ELEVENLABS_API_KEY', ''), 'Content-Type': 'application/json'})
    for wait in (2, 5, 12, None):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read(), int(r.headers.get('character-cost') or 0)
        except urllib.error.HTTPError as e:
            if wait is None or (e.code != 429 and e.code < 500):
                sys.exit(f"ElevenLabs refused {voice['name']} ({e.code}): {e.read().decode(errors='replace')[:300]}\n"
                         'Nothing was substituted. Fix this before you render.')
        except urllib.error.URLError as e:
            if wait is None:
                sys.exit(f'Could not reach ElevenLabs: {e.reason}. Nothing was substituted.')
        time.sleep(wait)


def save(mp3, out, pitch, tempo):
    """Trim the silence at both ends, then change pitch and tempo independently."""
    trim = 'silenceremove=start_periods=1:start_threshold=-45dB:start_silence={}'
    chain = [trim.format(.02), 'areverse', trim.format(.05), 'areverse']
    if pitch or tempo != 1:
        chain.append(f'rubberband=pitch={2 ** (pitch / 12):.6f}:tempo={tempo}:pitchq=quality')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'pipe:0', '-af', ','.join(chain), '-ac', '1', '-ar', '48000', str(out)],
                   input=mp3, check=True)


def main(a):
    if len(a) not in (3, 4) or a[0] not in PRESETS:
        sys.exit(__doc__)
    cast = PRESETS[a[0]]
    if a[1] == '--say':
        out = pathlib.Path(a[3])
        lines, folder = [{'id': out.stem, 'text': a[2]}], out.parent
    else:
        lines, folder = json.load(open(a[1])), pathlib.Path(a[2])
    folder.mkdir(parents=True, exist_ok=True)
    log = folder / 'voices.json'
    done = json.loads(log.read_text()) if log.exists() else {}
    lock = threading.Lock()

    def one(i):
        line = lines[i]
        role = line.get('role', 'narrator')
        if role not in cast:
            sys.exit(f"{line['id']}: no role {role!r} in {a[0]} (use {', '.join(cast)})")
        v = cast[role]
        # neighbours keep the intonation flowing, but only within one speaker
        near = [lines[j]['text'] if 0 <= j < len(lines) and lines[j].get('role', 'narrator') == role else '' for j in (i - 1, i + 1)]
        pitch, tempo = line.get('pitch', v['pitch']), line.get('tempo', v['tempo'])
        key = hashlib.sha1(json.dumps([v, line['text'], near, pitch, tempo], sort_keys=True).encode()).hexdigest()
        out = folder / f"{line['id']}.wav"
        if out.exists() and done.get(line['id'], {}).get('key') == key:
            return line['id'], done[line['id']], 0
        mp3, cost = request(v, line['text'], *near)
        save(mp3, out, pitch, tempo)
        info = dict(key=key, voice=v['name'], role=role, pitch=pitch, tempo=tempo)
        with lock:  # save each line at once, so a later failure never means paying for it twice
            done[line['id']] = info
            log.write_text(json.dumps(done, indent=1))
        return line['id'], info, cost

    with ThreadPoolExecutor(3) as pool:
        try:
            results = list(pool.map(one, range(len(lines))))
        except BaseException:
            pool.shutdown(cancel_futures=True)
            raise
    used = sorted({d['voice'] for _, d, _ in results})
    print(f"{a[0]}: {len(results)} lines by {', '.join(used)}; {sum(c for *_, c in results)} ElevenLabs credits")


if __name__ == '__main__':
    main(sys.argv[1:])
