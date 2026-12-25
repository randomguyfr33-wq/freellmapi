---
name: documentary-voice
description: Animated, fast-flowing short-form documentary narration with ElevenLabs (wide pitch swings, stressed key words, short pauses, clean studio sound). Use when recording narration for a "what if" or fact short, or when the Town Story Engine voice sounds flat, slow or gappy.
---

# Documentary voice

`documentary.py` records the script in one eleven_v3 take, shortens long silences, widens the pitch swings around a fixed centre and applies a light studio chain. Speech is never sped up. It copies a style of delivery, not a person: keep using a stock or owned voice.

## In the Town Story Engine
1. Copy `documentary.py` to `audio_tools/` and run `git apply engine.patch` in the engine folder (3 lines in `make_voice.py`).
2. In `settings.json`: `"voice": {"provider": "elevenlabs", "delivery": "documentary", "elevenlabs_voice": "bIHbv24MWmeRgasZH58o"}` (Will). Leave `delivery` out for the old behaviour.
3. `pip install praat-parselmouth soundfile numpy`; ffmpeg must be on PATH.

## Directing the read
Write `script_acted.txt` beside `script.txt`: the same words (checked), with
- CAPITALS on the one to three words per phrase that carry the meaning;
- a comma or `!` where a full stop would leave a hole ("Day ONE, you feel TIRED, but okay!");
- one style note per sentence: `[excited]`, `[surprised]`, `[amazed]`, `[laughing]`, `[happy]`.

## Targets (measured on a well-performing short)
| | aim |
|---|---|
| overall pace | 155 to 160 words a minute |
| pauses | about 0.2 s, none over 0.5 s |
| pitch centre | about 143 Hz for a young male voice |
| pitch range (5th to 95th percentile) | 15 semitones or more |

Check every word with speech recognition after recording. For the best result record two takes (stability 0 and 0.5) and keep the livelier version of each line.
