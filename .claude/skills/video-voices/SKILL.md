---
name: video-voices
description: Picks and records the right ElevenLabs narrator for each kind of short video, "What if" explainers or "In This Town" horror stories, and changes pitch or speed. Use before recording or re-recording any voiceover, narration or TTS for a Reel or Short, when a video is using a Kokoro or other fallback voice, or when the user asks to change, pitch or speed up a voice.
---

# Video voices

Each series has its own voice. Use ElevenLabs for both. Kokoro is a rough-draft voice only: never post it, and never switch to it without telling the user.

| Series | Preset | Voice | Sound |
|---|---|---|---|
| "What if" explainers | `what-if` | Liam | lively and curious, 1 semitone up, natural pace |
| "In This Town" stories | `in-this-town` | Adam, the narrator | the user approved this one; do not change it |
| | role `mom` | Serena | used in the finale |
| | role `unknown` | Daniel, whispered | the unknown number's messages |

The Town Story Engine has its own approved Adam step. Inside that project, use its step and not this one.

## Record

```bash
python3 .claude/skills/video-voices/voice.py what-if lines.json voice/
python3 .claude/skills/video-voices/voice.py what-if --say "What if the Moon vanished?" test.wav
```

`lines.json` is `[{"id": "l1", "text": "..."}]` and gives `voice/l1.wav` (48 kHz mono, silence trimmed). It reads the same files as the Kokoro step, so it can replace that step directly. Add `"role"`, `"pitch"` (semitones) or `"tempo"` to a line to change only that line.

It needs `ELEVENLABS_API_KEY` and ffmpeg. In a cloud session the network proxy adds the real key, so a placeholder value is fine.

## Rules

- **Re-time after a voice change.** Captions, scene cuts and sound effects follow the voice, so run the timing step again and then render.
- **Keep every video at 60 seconds or more.** Liam at his natural pace ran 3% longer than Kokoro `am_michael` at 1.1. Raising `tempo` to 1.12 cuts about 12%, so add words first.
- **Write numbers as words** ("six point three billion") and transcribe the result to check every line.
- **Check the credits.** Liam costs about 0.4 credits a character, roughly 380 for a 60-second video. The saved key cannot read the balance, so ask the user before a big batch.
- **If it stops with an error, tell the user.** Finished lines are kept, and the next run records only what is missing or changed.
- You cannot hear the result. Send the user a sample before using a new voice or a new pitch.
