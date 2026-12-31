# Kids Cartoons: how to make a day's videos

Every run makes **2 new stories x 3 languages (English, Hindi, Punjabi) = 6 films of 10+ minutes, plus 3 Shorts** (one per language, from whichever story has the funnier moment), 9 videos in all, and queues them for the YouTube channel **Kids Cartoons**.

## Files
- `epN_story.py`: the script. `TITLE={'en':(big,small),'hi':..,'pa':..}`; `SC[scene]` is a list of pauses (floats), cue marks (strings) and lines `(who, English, Hindi, Punjabi)`. Optional `CLIP={'epN':(scene, start cue, end cue)}` picks the 20 to 35 second Short. Copy the shape of `ep2_story.py`.
- `epN_scenes.py`: one drawing function per scene, plus new places, props and characters. Copy the shape of `ep2_scenes.py` (it ends with `from scenes import sub` and `FN=...`).
- `epN_audio.py`: `CUES` (music per stretch) and `effects()`. Styles are in `audio.py`; `song:<passes>:<voices>` makes a sung number.
- `thumb.py`: add a branch for each new episode, with words in all three languages.
- Characters: mina, toby, gus, mayor, ann, bob, lee, rosa (`char`/`A`), `puff`, `grandma`, `duck`, `owl`, `echo` (in ep2_scenes). Moods: happy sad angry scared surprised laugh shy closed sleepy. Poses: `POSE` in eng.py, and `dance`.
- From ep3 and ep4: `kite` Tara, `sheep`, `spider`, `balloon`, `umb`, `chairgus` (ep3_scenes); `dayc` (a Day), `tort` Madam Soon, `tin`, `bench`, `lens`, `board` (ep4_scenes). Voices added: kite, tort, bob, lee, rosa. `XH[name]` draws something on a head (hat, crown), `XB[name]` paints a face under the eyes; clear both at the end of a scene.
- From ep5 and ep6: `dragon`, `hill` (Dumple asleep), `sheep`, `rock`, `housefront`, `dhat` signs, `flower`, `tree`, `picnic`, `sitk` (sitting on grass) (ep5_scenes); `kulfi`, `kface`, `gwave`, `van`, `camel`, `road`, `bbase` (beach), `bathroom`, `pothat` (ep6_scenes). Voices added: drag, kulfi, wave.
- From ep7 and ep8: `noor`, `pip` (and `noork`, `pipk` as children), `lh` lighthouse, `beam`, `ship`, fog banks and `wb` (the valley at night), `lroom`/`rb` lamp room, `fpuff` (Puff full of lights), `mapv` (seen from above), `submarine`, `cow`, `table` (ep7_scenes); `sf` (a living shadow of anyone), `B` (an actor with a real shadow on the ground), `rabbit`/`goose`/`elephant` shadow pictures, `ant`, `statue`, `bed`, `lantern`, `candle` (ep8_scenes). Voices added: noor, pip, shad.
- `kit.py` (new, 30 December 2026) holds helpers with no episode data in them, so any episode may start with `from kit import *`: `flower`, `puffat`, `seat`/`flat` (sitting on a seat or the ground), `treat` (cake or laddoos), `confetti`, `poof`, `zzz`, `endcard`, `tint`, `images({...})` for new backgrounds. Put new general helpers there.
- From ep9 and ep10: `book` (living books, kinds cook, pir, knt, blue), `leaf` (a loose page), `L_` (library inside), `H_` Miss Hush, `fox`, `moonm`, `pic` (a storybook that fills the screen) (ep9_scenes); `snail`/`Z` Zoom, `ant`, `cupg` golden cup, `shoe`, `scarf`, `truck`, `TR` (race road at any time of day), `MC` (the world as small as a snail) (ep10_scenes). Voices added: hush, hushl (loud), cook, pir, knt, blue, zoom, dot.
- From ep11 and ep12: `ele`/`E_` Tiny the elephant (trunk goes where you point it), `hen`, `button`, `umb`, `tuba`, `bike`/`mbike`, `bear` Captain Bear, `pig` money box, `bobT` (trousers falling), `RG` Rosa's garden, `RM` rooms (`troom`, `mroom`, `shed`), `PT` evening garden party with lights (ep11_scenes); `globe` with any world inside, `TS` the town in the snow with giant things in the sky (`giant`, `finger`, `head`, `eye1`, `far=`), `AT_` attic, `dro` picture inside itself, `spin` town turning over, `slope`, `HB_` snowy hill, `knit` the knitted night, `plaster`, `biscuit`, `pea`, `cube` (ep12_scenes). Voices added: tiny, bigm.
- An episode's audio file may set its own `TH`, `THC`, `BO`, `BOC`, `SN`, `SNC` (32 beats each), so every story gets its own tunes.
- `sub` is added to every film automatically: the hand taps Subscribe, then the bell. Never remove it, the user asked for it.

## Steps
1. `bash setup.sh`. 2. Read EPISODES.md and the user's plan document; choose 2 ideas (the user's own ideas first). 3. Write both scripts. 4. `EP=epN CL=en python3 tts.py`, then print `Scene(n).m` and `.lines` and write scenes against the REAL line numbers. 5. Draw test frames of every scene with `shot()` in `render.py`, look at them, fix them. `EP=epN CL=en python3 t.py s01:12 s02:@L3+1,title+2` makes test sheets. Test one tall frame too (`VERT=1`). 6. `SHORTS=epA bash make_day.sh epA epB` in the background (SHORTS names the one story that gets Shorts) and wait for ALLDONE. 7. Check. 8. Queue. 9. Save the studio.

## Quality rules
- Real stories with a problem, a turn, jokes, a running gag and a warm idea shown through action. No two episodes with the same plot shape. Each story needs at least one brand new place and one new prop or character. YouTube takes monetization from channels that look templated.
- Gentle for ages 3 to 8. Nothing frightening for long, nothing dangerous to copy. All original: no existing characters, songs, brands or real people.
- Translate naturally, not word for word. Hindi names: मीना, टोबी, पफ़, दादाजी, धूलनगर. Punjabi: ਮੀਨਾ, ਟੋਬੀ, ਪਫ, ਦਾਦਾ ਜੀ, ਧੂੜਪੁਰ. Punjabi lines end with "." and never "।", and use only the letters the voice knows.
- Aim for 55 to 75 percent of the length being speech. `tts.py` stretches pauses to reach 10+ minutes, up to 1.6 times; English is the shortest, so check it.
- Pass `ww=` to `cam()` in ground scenes. Look for hands over faces and people hidden behind others.

## Checks before queueing
Every film is 10:00 or longer with picture and sound of equal length; every Short is under 60 seconds and 1080x1920; look at frames from the start, middle and end of each; run speech recognition on a sample of lines per language (whisper small for Hindi; it is weak at Punjabi). If a film fails and can't be fixed, leave that film out and say so. Never queue a broken film.

## Queueing (main branch of this repository)
1. Clone `main` separately. **YouTube accepts only 10 uploads per 24 hours on this channel** (seen on 26 December 2026: uploadLimitExceeded). So queue at most 9 new videos a run. Videos already in the list may still be waiting for that limit: `queue_video.py` keeps them until 48 hours after their publish time, never remove them by hand. The uploader sends videos due in the next 23 hours first, then late ones (moved to the next 10 PM). It stops at the first limit refusal: Google also allows only 100 upload tries a day (reset at 3 AM Toronto), and on 27 December 2026 hourly retries of every waiting video used them all up.
2. Write `day.json`: 9 entries, the 6 films first, then the 3 Shorts (`mkday.py` from the last run shows how, with chapters worked out from the real scene lengths). Films need `thumb`; Shorts don't. `language` en, hi or pa. `privacy` "public". `publishAt` = 22:00 America/Toronto on the target date, with the right offset (-05:00 winter, -04:00 summer). Titles up to 100 characters in the film's own language with a few English search words; Shorts' titles end with #shorts. Descriptions in the film's language, with chapters for the films.
3. `python3 queue_video.py day.json <main clone>`, then `bash push_queue.sh <main clone>`. It must print PUSHED and a count of at least 9. Only `main` and `upload-parts` in this repository may ever be force-pushed; never `studio`.
4. The user's own Google script checks every hour and uploads them as scheduled videos, already marked made for kids. They go public by themselves at `publishAt`. Say "queued", not "posted".

## Saving the studio (studio branch)
Commit new episode files and EPISODES.md to `studio` with a normal push. Don't commit voices, renders or models.

## Practical notes
- Commands in the shell stop after 2 minutes unless they are started detached: use `setsid nohup bash make_day.sh ... > log/day.txt 2>&1 < /dev/null &` and then wait in short turns.
- If the Punjabi voice download is cut off, continue it with `curl -C -` instead of starting again.
- `chk_voices.py` finds missing, too long or silent lines.
- `python3 chk_film.py ep7_en ep8_en_short` checks length, sound and size and makes a sheet of frames in /tmp.
- Record all voices before rendering: recording and rendering together makes both about four times slower.
- The workspace can restart in the middle. Files survive, so remove `out/*/tmp_*` and run `make_day.sh` again: finished pieces are kept.
- `asr2.py <every nth line>` checks speech (needs EP and CL). It reads Hindi roughly and often fails on Punjabi, so for Punjabi check that each line has a sensible length and loudness.
- Recording all six takes about 25 minutes and rendering about 65 minutes (27 December 2026).
- Don't import an older epN_scenes file from a new one: it stops when the scene lists differ. Copy the function instead.
- 30 December 2026: writing and testing took 45 minutes, voices 30 minutes (made while writing the scenes), rendering 75 minutes. If the speech checker download is cut off, fetch only whisper-small again with `curl -C -`.
- Keep the start and finish arches behind the characters: a pole in front of a face hides it.
- 31 December 2026: a brown door behind a head with brown hair looks like long hair; `snowtown` in ep12_scenes paints the town hall door green for that reason.
