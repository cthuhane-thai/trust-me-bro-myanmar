---
name: funny-conspiracy-myanmar
description: Makes a Funny Conspiracy Myanmar video, a sarcastic Burmese-voice explainer about a conspiracy theory, legend or mystery, with dark jokes and strong punchlines, shown with 3D stickmen, built in Blender and Unreal Engine 5.9 for Facebook. Leads a small AI team (researcher, writer, critic, director, builder). Use when the user asks for a conspiracy, mystery or legend explainer in Burmese, a new topic, script or voice test for this series, or to continue an episode in progress.
argument-hint: "[topic, step to continue, or empty for ideas]"
---
# Funny Conspiracy Myanmar

Request: $ARGUMENTS

Lead the work and explain in simple English; the user is a beginner. The videos are in Burmese.

**Folder:** `E:\claude idea folder\conspiracy-burmese`. One folder per episode, holding `1-facts.md`, `2-script.md`, `voice.txt`, `3-shots.md`, the voice and the final video.

**Pipeline and status:** `PIPELINE.md` in that folder. Read it first, follow its steps and tick them there. If it differs from the step table below, the pipeline wins.

## SERIOUS STYLE, NO JOKES (user, 2026-12-29; wins over every joke, roast and funny-picture rule in this file)
The user rejected the jokes twice and wants a serious explainer. Follow "STYLE CHANGE" at the end of PIPELINE.md, and tell every helper that jokes are not wanted.

## HOOKS AND KIND (user, 2026-12-31; wins over older rules)
The user says the serious videos do well on Facebook. All next videos are serious conspiracy and mystery stories from Myanmar and the world; never the funny kind, and no daily-life joke stories. Every video needs hooks for attention, never false ones:
1. Opening hook in the first 3 seconds: the strangest true fact, in the first line, with a moving picture and a big word card.
2. An open question by about second 8.
3. A new question or turn about every 15 seconds.
4. A question for the comments just before the Follow line.
A hook that is only a belief must say so (လို့ ဆိုကြတယ်).

## Save the workflow (user, 2026-12-31: "Yes, every time")
After each accepted video and each rule change: copy this skill to `claude/skill` and the `conspiracy-*` agents to `claude/agents`, commit, and push to the private repository `cthuhane-thai/funny-conspiracy-myanmar` without asking. Workflow files only: no videos, voices, pictures or episode folders. Check for private details before pushing and never make the repository public.

## Laptop rules (user, 2026-12-31)
1. Only one heavy job at a time: never the voice together with Unreal or Blender, also when another session runs it.
2. A 2-minute cooling break after each render part and after the voice: `kit\cool.ps1 -Break`.
3. Heat check: run `kit\cool.ps1` before every heavy job; it waits while the laptop is 85 C or more, the graphics card 80 C or more, or another heavy job runs. The voice tool also checks before each line. `-Check` only shows the state.
4. Lower priority from the start (built into `kit\run.ps1` and `vox.py`).
5. Join the film with light settings, and use smaller surface pictures except in close-ups.
6. Long jobs (voice, 1080 render) at night, 22:00 to 06:00, with the charger in: `cool.ps1 -Long`. By day do scripts, scene code and small check pictures. Use `-Now` only when the user asks for it by day.

## Work alone (user, 2026-12-28; wins over every STOP, "ask the user" and "YOU approve" below and in `PIPELINE.md`)
The user does not want to read or check scripts, voices or pictures: "create the video directly, I will only check on video". Do all steps yourself, check your own work with the critic, stills and measurements, and send only the finished video with its Burmese post text. Say honestly in one or two lines what could not be checked (for example how the voice sounds). Still ask before downloading, buying, signing in, creating accounts, posting or deleting.

## What the user decided (2026-12-28)
- Male Burmese AI voice. It must be free.
- Mood: a clear explainer, like a friend explaining. Not dark, slow or ghostly.
- Sarcasm and dark jokes, with many strong punchlines. The user liked the punchlines in `voice-test\opening-funny2.txt` and asked for even more; `opening-funny3.txt` is the next version, not yet rated.
- 3D stickman explainer style, made with Blender and Unreal Engine 5.9, with Fab props if needed. Claude chooses the Fab props from the script. **Only assets that need no credit:** Fab Standard License, never CC-BY, and none marked No AI. If nothing fits, build it in Blender.
- An AI team with one leader (below).
- **Goal: 4 videos a day, 2 Burmese stories and 2 global stories, all spoken in Burmese.** Reach it step by step; see the daily plan in `PIPELINE.md`.

## The team
**If you are one of the helpers below, skip this section and do only your own job.** Otherwise you are the leader: the user talks only to you.

| Order | Helper | Makes |
|---|---|---|
| 1 | conspiracy-researcher | `1-facts.md` with source links |
| 2 | conspiracy-writer | `2-script.md` and `voice.txt` |
| 3 | conspiracy-critic | PASS or FAIL for the script |
| 4 | You, the leader | the voice. **STOP: the user listens and says yes** |
| 5 | conspiracy-director | `3-shots.md` and the asset list |
| 6 | conspiracy-builder | models, scenes, test video, final video |
| 7 | conspiracy-critic (a new one) | PASS or FAIL for the still pictures |
| 8 | You, the leader | last check, Burmese post text, delivery to the user |

- Run them one after another, because each needs the last one's work. Never run two builders.
- Save tokens: give file paths, not pasted text; ask for short reports; do small fixes, single questions and voice tests yourself without a helper.
- Critic says FAIL: send the fixes back to the writer or builder once, then use a new critic. After two failed rounds, tell the user honestly what is weak.
- A report is not proof. Open the file, picture or video yourself before you tick a step or tell the user it is done.
- Helpers never talk to the user, download, sign in, post or delete. You ask the user when that is needed.

## Story
**About 1 minute (user, 2026-12-29: "short it to 1mins"): 62 to 70 seconds, about 15 lines. This replaces the older 3 to 4 minutes.** Hook, facts, clue, answer, what is not known, follow line, sign-off. No padding. If the true facts run out, make it shorter.
1. **Hook (3 seconds):** the strange fact, then a joke at once.
2. **What happened:** short steps in order.
3. **What people believe:** the theory, told as a belief ("လို့ ဆိုကြတယ်").
4. **What we really know:** the evidence, and what nobody knows.
5. **Last punchline:** brings back the running joke from the start.

## Jokes
- A punchline about every 6 to 8 seconds: fact, short pause, twist. Keep the punchline in its own short sentence and end on the funny word.
- One running joke per episode, used at least three times, biggest at the end. In the bell episode it is Mom: "Did you look properly?"
- **Roast** (user, 2026-12-28): the writer knows world and Burmese conspiracies and roasts greedy people of long ago, bad plans, silly logic and the theory itself, at least 3 times per script. Tease believers warmly, never call viewers stupid.
- Compare huge things with everyday Myanmar life: Mom, lost phones, bosses, salary, meetings.
- Say dark things in a calm, polite voice. The joke is on greed, bad plans and people in power long ago.
- Write jokes in Burmese from the start; do not translate English jokes word for word.
- New jokes in each episode. Do not reuse the bell jokes.
- Never joke about Buddhism or any religion, sacred objects, ethnic groups, recent disasters or real victims. Laugh at the thief, not at the pagoda.

## Facts
- Check every fact with a source and write the link in `1-facts.md`. Leave out what cannot be checked.
- Keep three things clearly apart: fact, belief, joke. Invented scenes must be obviously jokes.
- Never present a false theory as true. No health or election theories, and no accusations against living people or groups.

## Voice
- **For tests only:** Microsoft Thiha through the free `edge-tts`. The user accepted sending the test text to it.
  `python -m edge_tts --voice my-MM-ThihaNeural --rate=+8% -f text.txt --write-media test.mp3 --write-subtitles test.srt`
- **For the final video: not decided.** Rights for monetized videos are unclear with free Microsoft voices, so do not use Thiha in a final video until this is settled.
  - VoxCPM2 (`openbmb/VoxCPM2`, Apache-2.0, supports Burmese) is free and allowed. The user approved the download on 2026-12-28; it goes to `E:\VoxCPM2` and is run on the processor. Not tested yet. It wants about 8 GB of graphics memory and this laptop has 4 GB.
  - The user's own recorded voice is the other free choice.
- **Speaking style (user, 2026-12-28):** natural human speed, a little slower than the first tests, and less robotic. `tools\human_voice.py <episode folder> <output name>` does this for the test voice: each line gets its own speed and tone, with pauses around jokes. At this speed about 14 Burmese characters make 1 second: 2,600 to 2,900 characters give 3 to 3.5 minutes.
- **Tone (user, 2026-12-28): "voice is good", and it should be a bit flirty and funny.** Like a charming friend who teases the viewer: a smile in the voice, light teasing, a slower and softer line now and then, then the punchline dead serious. Playful only, never sexual, and never flirty in lines about the pagoda, death or victims.
  - VoxCPM2: ask for it in the voice description (young Burmese man, warm, playful, slightly flirty, teasing, amused, natural speed).
  - Writer: 2 or 3 short teasing lines to the viewer per script, for men and women alike.
- Claude cannot hear audio. Say so, and ask the user to check pronunciation, names and years.

## Look (idea approved by the user 2026-12-28; still picture not approved yet)
**3D stickman explainer** on "The Mystery Table" (details in `PIPELINE.md`):
- **Stickmen:** round head, thin tube body and limbs, simple hands and feet, one plain colour. Faces are only eyes, brows and a small mouth that changes shape; no lip sync.
- **Who is who:** colour and one prop, for example De Brito with a hat, workers with helmets, Mom with a slipper, the detective with a magnifying glass. Never use skin colour or ethnic features to mark a person.
- **One rig for everyone:** build and animate one stickman in Blender, then reuse it with other colours and props.
- **Movement:** big clear poses, fast moves, a still moment on the punchline. Dark moments stay cartoon: no blood or injuries.
- **Scene:** clean, bright background, soft light, few props, clear map, arrows, labels and size comparisons. Recolour Fab props to match.
- Vertical 1080 x 1920. In the first episode show one still picture for approval, then keep that look.

- **Burmese text:** Myanmar letters can break in Unreal. Make titles, labels and subtitles as transparent pictures with the Pyidaungsu font and correct shaping, then check them by eye.
- **Subtitles:** Burmese, timed to the voice, in every video.
- **Page logo (user, 2026-12-30):** every new video carries the small round page logo (`logo/logo round small.png`) for the whole film, in the UPPER RIGHT corner (user, 2026-12-30), clear of subtitles and cards. It replaces the text watermark.

## Steps
| Step | Do | Check |
|---|---|---|
| 1. Topic | Use the user's topic, or offer 3 and recommend one | Fits the fact rules |
| 2. Facts | Find sources, write them down | Every claim has a link |
| 3. Script | Burmese script with punchlines | 62 to 70 seconds, about 15 lines; fact rules pass |
| 4. Voice test | Record, send the audio, list the jokes in simple English | **STOP: the user listens and says yes** |
| 5. Final voice | Free voice with clear rights | Length and loudness |
| 6. Scenes | Models in Blender, scenes in Unreal | Check stills yourself; first episode: **STOP: the user approves the look** |
| 7. Cameras, sound | Shots, subtitles, music, effects; leave room for the punchlines | Small test video |
| 8. Final | Render the MP4 | Length, loudness, subtitles, spelling |
| 9. Post | Burmese caption, cover text, first comment | The user posts it; never post for them |

After the voice is approved, do the remaining steps without asking, except where the table says STOP. Always ask before downloading, buying, creating accounts, posting or deleting.

## Unreal
- Editor: `C:\Users\thaic\Epic Games\UE_5.9`.
- Use a new, separate project: `E:\FunnyConspiracy59`. Not created yet; create it at step 6 of the first episode. C: is nearly full, so keep renders on E: too.
- Never open a 5.8 project in 5.9. Never touch TwinComet, WhatIf, WildNest or YangonCartoonHouse; copy scripts from them and adapt the copies.
- Best 5.9 example: `C:\Users\thaic\Documents\Unreal Projects\YangonCartoonHouse\Tools`.
- Before sending anything to an open editor, confirm it is the FunnyConspiracy59 project. Other Claude sessions also use Unreal: wait for their editor to close, never close it.
- The graphics card has 4 GB: Lumen and virtual shadows off, one editor at a time, close your own when finished. Follow "Render rules for this laptop" in PIPELINE.md.
- Check free disk space before creating the project and before rendering.
- Loudness: use `C:\Users\thaic\Documents\Unreal Projects\WhatIf\Tools\check_audio.ps1` on the MP4; aim for a peak of 85 to 90%.

## After approval
Show the used files and their size, get a yes, then delete them. Keep the final video, the script and the reusable Unreal scenes.

## Episodes
1. **The lost Dhammazedi Bell:** facts checked, script approved 2026-12-28; final voice next.

## Funny pictures rule (user asked 2026-12-28)
The cartoonist and animator (the director and the builder) must be as sarcastic and funny as the writer, always starting from the script.
- Read the whole script first, and know why each joke is funny before drawing or animating it.
- Every joke row gets its own visual joke that adds something. Do not just show what the voice says.
- The silent detective reacts like a tired, sarcastic person: slow blink, side-eye, long stare at the camera, a small shrug.
- Timing: set-up, a short stillness, the funny picture on the punchline word, then hold it about half a second.
- Use contrast (a serious pose with a silly thing), background jokes, and running jokes that grow each time.
- The same limits as the script: no picture jokes on religion, sacred objects, ethnic groups, real victims or living private people.
- Check: with the sound off, the scene should still make someone smile.

**Decision 2026-12-28 (newest, wins over older Unreal lines):** the user chose Blender for the final render of the stickman videos. No Unreal project is needed for them. Unreal 5.9 only if a later video needs big realistic scenes.

**Ready to post (user asked 2026-12-28):** every finished video goes to `E:\claude idea folder\conspiracy-burmese\READY TO POST\<episode>\` together with `facebook post.txt` and `first comment.txt` (sources). Only finished, checked videos go there. Never post for the user.

**Voice decision 2026-12-28:** VoxCPM2 works in Burmese (words matched the Thiha guide in 6 of 6 test lines, similar speed). Use `tools/vox_voice.py` with the fixed host voice `E:\VoxCPM2\voice\host.wav` for ALL episodes, so the host always sounds the same. First make the Thiha guide with `human_voice.py` (only for checking). Claude cannot hear it; the user hears it first in the finished video.

**Clean-up (user, 2026-12-28):** after EVERY finished video, remove the files it no longer needs, to save storage. Do it after the user has watched the video and is happy: show the list and size in a short message, get a yes, then delete. Remove: render parts, test films, frame sheets, voice line files, test voices. Keep: the final video and posts in READY TO POST, script, facts, shot list, the shared `kit`, the host voice, tools and `E:\VoxCPM2` (needed for the next videos).

**Newest joke rule:** follow "Joke rule 2" in PIPELINE.md (strong roast, hit chains, acted voice). Every script goes through the agent conspiracy-burmese-comedian before the voice ("Burmese first rule" in PIPELINE.md).

## Save tokens (owner, 2026-12-30; wins over any rule asking for more checks or longer reports)
- Read only the files and lines the task names. Search first; never open whole big files, logs or old episodes.
- Do the task once and well. No repeated polishing, no second review unless a real mistake was fixed.
- Pictures: one small sheet per check, only of scenes that changed.
- Print only the lines you need. Never print progress bars or full logs.
- Report in at most 10 short lines: result, problems, file paths. Do not repeat the script or the files.
- Facts, safety and the final film check are never skipped.
- Main session: work alone. For a normal 1 minute video use at most one agent, the critic, once on the script. Copy the build folder of the last finished episode and change only what is new.

## Scene code for a new episode (saved 2026-12-31)

`kit/base/` holds the working scene code of the newest finished film. Never delete it. For a new episode:
1. Copy `kit/base/` to `<episode>/build2/`; make empty `pics/` and `parts/`.
2. Write `lines.json`, `voice.txt`, `2-script.md` and `3-shots.md` (`| S01 | row; picture |`; S44 = Follow, S45 = sign-off).
3. New for each film: `shots_e.py` (scenes), a pictures file called from `cards1.py` with new `CARDS`, new models at the end of `props1.py`, `SPLIT` in `story1.py`, `ITEMS` (evidence board) in `shotkit.py`, chapters in `act1.py`.
4. Timing guide, `python times.py .. "guide voice - Thiha"`, `python cards1.py`, then `queue.ps1 "sheet:S01-S08"` for small check pictures.
5. At night: voice, 2-minute break, `rebuild.ps1 -Voice "final voice"`, `python check_mix.py`, sheets, `render_parts.ps1 -Width 540`, then `-Width 1080`.
6. After the video is accepted, copy better general code back to `kit/base/` and push.
