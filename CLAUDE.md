# Paper Crown Crooks: production guide

YouTube Shorts channel @papercrowncrooks. True stories about impostors and con artists, in comic book style, English voice-over, always 3 parts of 35-48 seconds. The owner writes Dutch (use je/jij).

## Rules for a story
- True and historical: everyone in it is dead, no living people, no gore, no recent victims. Nobody already in `stories.md`.
- Check every claim against at least two web sources before writing. Leave out what sources contradict. Never invent quotes or numbers. Use soft words ("about", "some") where sources differ.
- No nudity, no jokes about religion or ethnicity, no caricatures of a people.
- Simple spoken English, short sentences. Sentence 1 is the hook. Each part makes sense alone. Part 1 and 2 end on a cliffhanger, part 3 ends on a three-beat closer.
- Every story gets its own new drawings (main character, places, objects). Do not reuse the same scenes with other words: YouTube does not pay for template videos.

## Setup in a fresh session
    pip install --break-system-packages -q kokoro-onnx soundfile opencv-python-headless scipy pillow playwright
    export PYTHONPATH=$PWD/kit
Chromium is needed for the drawings (playwright). The voice model downloads itself from GitHub releases.

## Steps (copy the way stories/002-caraboo is built)
1. `stories/NNN-name/story.json`: title, `say` (IPA for odd names, max 6), 3 parts with `[sentence, pause]`. Then `python3 ../../kit/tts.py`.
2. `drawings.py`: `from art2 import *`, make new layers as `'name':(w,h,svg)`, `draw(NEW)`. Look at the PNGs in `lay/`.
3. `ep1.py`, `ep2.py`, `ep3.py`: scene functions `(f,t)`, then `SC`, `IMP` (thumps), `POPS`, `COINS`, `SEA`, `BUZZ`, `STOP` (music turns dark). `m(i)`/`e(i)` = start/end of sentence i. End part 1 and 2 with `cont(...)`, part 3 with `fin(...)` and `END=e(last)+3.0`.
4. Preview stills: `EP=1 python3 ../../kit/comp.py st 1.5 4 8 ...` and look at `st1.png`. Captions sit at y=1500: faces and texts must stay above y=1400 (people: y=1365, scale 1.12). Nothing cut off at the edges.
5. `bash ../../kit/make.sh 1` (2, 3). Check duration and loudness (about -14 LUFS), look at a few frames.
6. `thumb.py` with thumblib: ONE picture for the whole story, only the part number differs. Another background colour than the previous story. No spoiler of the ending.
7. `bash kit/publish.sh stories/NNN-name` prints public links for upload.
8. Upload each part as private with `publishAt`, set the thumbnail, check the status, update `stories.md`, commit and push to main.

## Upload settings
- Title: `<Hook title> (Part N)`. Description: 2-3 sentences, next part teaser, `Voice-over made with AI.`, `#history #truestory #shorts`.
- Category 27, language en, not made for kids, notify_subscribers false on upload.
- One part per day at 17:00 Europe/Brussels, the first free day after the last planned video.
- Zapier's free plan allows 5 YouTube uploads per rolling 24 hours ("throttled without retry" means that limit). One story is 3 uploads, so never upload two stories within 24 hours. If a part cannot go up, put it with all its details under "Nog te uploaden" in `stories.md`; the next run uploads it first. `publish.sh` replaces the media branch: only run it for a new story when that list is empty.
