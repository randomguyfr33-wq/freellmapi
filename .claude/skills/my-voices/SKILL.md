---
name: my-voices
description: The user's saved narrator voices by name, "ZACH D" (what if and fact shorts) and "KAI" (In this town stories). Use whenever the user names one of these voices, or before recording narration for either kind of video.
---

# Saved voices

| Name | Use for | Voice |
|---|---|---|
| ZACH D | "What if" and fact shorts | ElevenLabs Will with the documentary delivery |
| KAI | "In this town" stories | ElevenLabs Adam with the Town Story Engine settings |

```bash
python3 .claude/skills/my-voices/speak.py KAI script.txt out.wav
python3 .claude/skills/my-voices/speak.py "ZACH D" script.txt out.wav
```

Settings are in `voices.json`. For ZACH D, write `script_acted.txt` beside the script to direct the read (see the documentary-voice skill).

- Only change a saved voice when the user asks. Add a new one under a new name.
- Never swap in another voice if recording fails: stop and tell the user.
- The names are private labels. Do not put them in posts or captions, or present the voice as a real narrator.
- Takes differ slightly each time. Re-time captions and scenes after recording.
