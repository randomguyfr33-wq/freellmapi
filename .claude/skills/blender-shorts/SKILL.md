---
name: blender-shorts
description: Makes realistic 3D "what if" and fact shorts (9:16, 60 to 90 s) entirely in code with Blender - real-looking people, cinematic light, ZACH D narration, captions, music and effects - then reviews and posts them. Use when making, finishing or posting one of the user's what if videos.
---

# Blender shorts

Look: believable people and rooms, dim cinematic light (one warm key, one cool rim), shallow focus, slow push-ins, a cut every 1 to 3 seconds that shows exactly what the voice is saying, white captions. `films/sleep/` is a finished example: read its `shots.py` before writing your own and import its sets (`livingroom, bedroom, hall, kitchen, sixties, arcade, desk, nightlight, sit, hold, rest, shotcam`).

## Setup and commands
```bash
K=.claude/skills/blender-shorts; bash $K/setup.sh; P=~/shorts/venv/bin/python      # about a minute
$P $K/engine/narrate.py FILM                 # voice + timing.json (about 900 credits)
$P $K/engine/render.py FILM st "A 0.2,1.4" "B 1"    # test frames -> ~/shorts/films/FILM/st.jpg, look at it
$P $K/engine/render.py FILM hd "A 0.2"       # the same at final quality, about 25 s each: check faces and hands up close
$P $K/engine/render.py FILM draft            # the whole film small and rough in about 10 minutes -> draft_*.jpg, look at every sheet
$P $K/engine/render.py FILM all              # every frame at final quality, about 11 h, in the background; run again to carry on
$P $K/engine/render.py FILM status
$P $K/engine/finish.py FILM                  # ~/shorts/films/FILM/FILM.mp4
$P $K/engine/review.py FILM 1                # then 2, then 3
```
`all` pauses itself after 115 minutes (background commands stop at 2 hours): start it again each time, it skips finished frames. **Order: stills, `hd` close-ups, `draft` of the whole film, fix everything, only then `all`.** While it renders, write and build the next film, but keep test renders short because they slow it down. Commit scripts, shots and mixes as you go; the machine is temporary. Never commit videos, frames or voice files (public repo).

## One film = a folder in films/
- `script.py`: `L` (one string per sentence group; caption phrases split by `|`, `spoken~shown`; captions up to about 22 characters) and `ACTED` (the same words directed for the voice: CAPITALS on key words, `!` or commas in place of full stops, `[excited]`-style notes). Start from `scripts/FILM.md`. **It needs 155 to 165 words**: most scripts are short, so add one or two facts. Check every fact, old and new, against a reliable web source and keep the links in `facts.md`.
- `shots.py`: `from kit import *`, one function per shot that builds the set and returns `(up, D)`; `up(t)` poses everything for time t and must depend only on t. Then `FN=dict(A=A,...)`, `SPEED=1.0` and `CUTS=[('A',0,0),...]` = (shot, start in film seconds, first frame inside the shot). Take cut times from `Q` in `timing.json`. About 25 to 32 shots.
- `mix.py`: see `films/sleep/mix.py` and `engine/snd.py`; new films can call `put` with film times directly.
- `caption.txt`: the post caption.

## Things learned the hard way
- Units are metres, z up, people face -y. `make('guy')` etc. from `cast.py` (guy, randy, doc, woman, friend); `make(name, **overrides)`. Keep one lead character in the same clothes through a film.
- Pose order: `h.reset()`, pose, `h.expr({...})`, `h.apply()`. `hold(h, side, world_point, pole=, fingers=, palm=)` puts a hand on something. Palm is the direction the palm faces.
- **Hands are the usual fault**: fingers through mugs, phones or tables, and floating props. Zoom in on every hand.
- Camera: at fov 30 to 50 the frame is narrow. Keep faces and signs off the edges and above the captions (y 1400 to 1600 of 1920).
- Light: area lights of 5 to 60 W indoors, world strength .1 to .3. Expressions: calm smile grin shock worry sad angry tired yawn sleep talk confused.
- No people needed for space or nature shots: spheres with painted textures (`art.py` style, PIL), emission for suns and stars, `bokeh`, particles as small meshes. Final quality is full HD, 6 samples, thorough denoising, about 24 s a frame. If `status` says a film needs more than 13 h, find the slow shots and set `SPP={'B':4}` for them in shots.py; if under 8 h, raise the samples.
- No real logos, brands or living people's likenesses. Never copy another channel's characters, logo or script.
- Every film is over 60 seconds, always.

## The three reviews (the user requires all three before posting)
Do them separately, in order. **Open and look at every sheet**, zoom in on faces and hands, and write down what you checked. Any fault: fix it, re-render that shot (move its frames out of `fr/`), finish again and restart at review 1.
1. **Picture**: glitches, odd hands or faces, things passing through each other, clothes, props and rooms that change between shots, flicker, picture not matching the words.
2. **Sound and captions**: every word against the script, caption spelling and timing (within .3 s), nothing cut off, about -14 LUFS, no gap over .6 s.
3. **Final file**: watch it whole: over 60 s, 1080x1920, nothing black or frozen, every fact still right.

## Space
`from space import *` (instead of `kit`) gives `earth, moon, mars, sun_ball, glare, stars, sunlight, face(lon,lat)`: real public domain NASA maps, prepared by `engine/spacetex.py` (setup.sh runs it). See `films/_space/shots.py` for one test shot of each. To give credit in facts.md: NASA Visible Earth, NASA SVS / LRO, NASA/JPL/USGS.
