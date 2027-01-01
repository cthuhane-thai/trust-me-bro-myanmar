---
name: trust-me-bro
description: Makes a serious Burmese-voice mystery explainer of about 1 minute for the Facebook page ယုံပါ ဘရို (project folder conspiracy-burmese), about a conspiracy, legend or unsolved mystery from Myanmar or the world, with strong hooks and 3D stickmen rendered in Blender. No jokes. Use when the user asks for a conspiracy, mystery or legend video in Burmese, a new topic or script for this series, to continue an episode in progress, or about the future plan with Ollama and PostgreSQL.
argument-hint: "[topic, step to continue, or empty for ideas]"
---
# Trust Me Bro Myanmar (page: ယုံပါ ဘရို)

Request: $ARGUMENTS

**The videos are serious.** No jokes in the words, voice, pictures, sounds or post.

Explain to the user in short, simple English. The videos are in Burmese only, for a Burmese audience.

**Folder:** `E:\claude idea folder\conspiracy-burmese`. Status, next episodes and the future plan: `PIPELINE.md` there.

## Start here
1. Read "Next videos" in `PIPELINE.md` and look in the episode folder to see which step is done.
2. Continue at the first step in the table "Steps" that is not done. Never repeat a finished heavy job.
3. Before any heavy job run `kit\cool.ps1 -Check`.
4. Follow the rules below; they are all the user's own decisions.

## How we work
- Do all steps alone. The user checks only the finished video, not scripts, voices or pictures. Tell them when it is ready, and say honestly what could not be checked (Claude cannot hear the voice).
- Ask before downloading, buying, signing in, creating accounts, posting or deleting. Never post for the user.
- Other Claude sessions also use Blender and Unreal: wait for them, never close a program you did not start.

## Style
- Calm, serious documentary storyteller.
- About 1 minute: 62 to 70 seconds, about 15 lines, always over 60 seconds.
- Kinds: strange, rare conspiracy and mystery stories from Myanmar and the world.

## Hooks (every video, never false)
1. First 3 seconds: the strangest true fact in the first line, with a moving picture and a big word card.
2. An open question by about second 8.
3. A new question or turn about every 15 seconds.
4. A question for the comments just before the Follow line.

How to make a strong hook:
- Write three different ones and keep the one a stranger would stop for. Start in the middle of the strange thing; never with a date, a greeting or the background.
- One picture in one short sentence: a thing, and what is impossible or missing about it.
- Line 2 must make the question bigger, not explain it. Give the answer late.
- Test: would it still be true if a careful viewer checked the source? If not, change it.

## Grow the audience (user, 2026-12-31: the serious videos work)
- **Interesting facts in almost every line** (user, 2027-01-01): collect about 10 surprising checked facts first, keep the best, and drop a topic that has fewer than 6. No filler lines.
- **Rare topics first:** stories most Burmese viewers have not heard, with a real unanswered question and good sources. Mix Myanmar and world stories. Check that the page has not told it.
- End with a question that two people can answer differently. No "share this or else", no begging, no false promise.
- First line of the post = the hook in other words. The sources go in the first comment.
- When a story truly links to an older or next video, say so in the post.
- Learn: ask the user now and then for the Facebook numbers (views, average watch time, shares, new followers) and make more of the kind that keeps people watching. Never promise a number of views.

## Story order
Hook, what happened, what people believe, the clues, what is really known, what nobody knows, comment question, Follow line, sign-off.
- Follow line: ask to press the button on the page (ခလုတ်လေးကို နှိပ်ထားပါ) while a big Follow button shows. The voice never says ဖော်လို.
- Sign-off, always the last line: "ငါ ပြောပြမယ်။ ယုံပါ ဘရို။" with the red sign.

## Facts and limits
- Every claim has a source link in `1-facts.md`. Leave out what cannot be checked.
- Keep fact and belief apart. A belief is told as a belief (လို့ ဆိုကြတယ်, တဲ့). Never present a false theory as true, and never accuse a named person of something unproven.
- Show religion, sacred objects, kings, ethnic groups and victims with respect. No living private people, no health or election theories, nothing that blames a country or group today.
- Natural spoken Burmese in Myanmar Unicode, numbers written as words, short sentences. It must not sound translated.

## Look
- 3D stickmen: round head, thin limbs, one colour and one prop or hat each; eyes, brows and a small mouth. Never skin colour or ethnic features.
- Darker mood, soft light, slow camera, clear maps and diagrams. No gags or silly faces.
- Vertical 1080 x 1920, 30 frames a second, rendered in **Blender**. Unreal is not needed.
- Cards: green = fact, yellow = belief, white = question. Card words are copied exactly from the script.
- Burmese subtitles in every video, at most two lines. All Burmese text is made as pictures with the Pyidaungsu font.
- Small round page logo (`logo\logo round small.png`) in the UPPER RIGHT for the whole film; it hides at the red sign.
- Fab or other assets only if no credit is needed (Fab Standard License, never CC-BY, not marked No AI).

## Voice
Voice C (`E:\VoxCPM2\voice\host_C.wav`), calm and serious, for all videos; free. Run from the project folder:
- Set `CALM=1`, `HF_HOME=E:\VoxCPM2\hf`, `TMP` and `TEMP=E:\VoxCPM2\tmp`, `PYTHONIOENCODING=utf-8`, then `E:\VoxCPM2\env\Scripts\python.exe tools\act_voice.py "<episode>" "final voice"`. About 1 hour or more; needs 12 GB of free memory; finished lines are skipped on a restart.
- The Thiha voice (`tools\human_voice.py`) is only a timing guide. Never use it in a finished video.

## Laptop rules (Ryzen 7 6800HS, RTX 2050 4 GB, 31 GB)
1. Only one heavy job at a time: never the voice together with Blender or Unreal, also when another session runs it.
2. A 2-minute cooling break after each render part and after the voice: `kit\cool.ps1 -Break`.
3. `kit\cool.ps1` before every heavy job; it waits while the laptop is 85 C or more, the graphics card 80 C or more, or another heavy job runs. `-Check` only shows the state.
4. Lower priority from the start (built into `run.ps1` and `vox.py`).
5. Light settings when joining the film; smaller surface pictures except in close-ups.
6. Start the voice and the renders right away, day or night, with the charger in: `cool.ps1 -Long -Now`, `render_parts.ps1 -Now`. Never make the user wait for the night (user, 2027-01-01). Rules 1 to 5 stay on.

## Steps
| Step | Do | Check |
|---|---|---|
| 1. Topic | The user's topic, or the next one in `PIPELINE.md` | Rare, fits the limits |
| 2. Facts | `1-facts.md` with links, beliefs, unknowns, do-not-use list | Every claim has a link |
| 3. Script | `2-script.md`, `lines.json`, `voice.txt` | Hooks, facts, 62 to 70 s; critic once |
| 4. Shots | `3-shots.md`: `| S01 | row; picture |`; S44 = Follow, S45 = sign-off | Every line has a picture |
| 5. Scene code | Copy `kit\base\` to `<episode>\build2\`, make empty `pics\` and `parts\`, write the new parts (below) | Code check passes |
| 6. Timing guide | `python tools\human_voice.py "<episode>" "guide voice - Thiha"`, then in build2 `python times.py .. "guide voice - Thiha"` and `python cards1.py` | Length; subtitles at most two lines |
| 7. Check pictures | `queue.ps1 "sheet:S01-S08"` and so on; look at every scene | Hands, faces, cards, text, nothing hidden |
| 8. Voice | Voice C, then a 2-minute break | Every line passed, length |
| 9. Rebuild | `rebuild.ps1 -Voice "final voice"`, `python check_mix.py`, sheets again | Loudness, timing |
| 10. Test film | `render_parts.ps1 -Width 540` | Sync, dark or frozen pictures |
| 11. Final | `render_parts.ps1 -Width 1080 -Now` | Length, loudness, sync, text, logo |
| 12. Deliver | `READY TO POST\<episode>\`: video, `facebook post.txt`, `first comment.txt` with sources | Tell the user it is ready |
| 13. After "I accept it" | Show the used files and sizes, get a yes, delete them; push the workflow | Final video still opens |

New code in each film: `shots_e.py` (scenes), a pictures file called from `cards1.py` with new `CARDS`, new models at the end of `props1.py`, `SPLIT` in `story1.py`, `ITEMS` (evidence board) in `shotkit.py`, chapters in `act1.py`.

Clean-up keeps: finished videos and posts, facts, script, shot list, small scene code files, `kit`, `tools`, `logo`, `E:\VoxCPM2`. Never delete `kit\base\`; copy better general code back into it after an accepted video.

**Final film check (step 11), all must be true:**
- [ ] 1080 x 1920, over 60 seconds, voice from the first second to the sign-off
- [ ] Loudness peak 85 to 90%, music and effects never cover a word
- [ ] Subtitles match the voice in time and words, at most two lines, nothing cut off
- [ ] No black, frozen or empty pictures; no hand, card or person hidden by mistake
- [ ] Logo upper right, Follow button, red sign at the end
- [ ] Facts and beliefs shown as in `1-facts.md`

**Post format (step 12):** `facebook post.txt` = the hook in other words, 2 or 3 short serious lines, the comment question, 3 to 5 hashtags. `first comment.txt` = the source links, and what is fact and what is belief. All Burmese, no jokes.

## Mistakes we already made (do not repeat)
- A person faces the camera, so their RIGHT hand is at minus x. Mixing it up crosses the arms.
- Big sparkles, coins or cards over a face or a tower: check every sheet for things in front of the subject.
- Outdoor scenes in STORM light look dead when they need detail; use DUSK or DAY and add windows or trees.
- Date cards go beside a tall building, not on top of it.
- A picture that comes after the word that explains it is too late; start the movement a little earlier.
- Scene code was once lost in a clean-up. It is now in `kit\base\` and in git.

## The team
**If you are one of the helpers, skip this section and do only your own job.** Otherwise you are the leader, and the user talks only to you.

| Order | Member | Job | Gives | Must not |
|---|---|---|---|---|
| 0 | **Leader** (you) | Chooses the topic with the user's wishes, runs all steps, voice, last check, delivery | Finished video and post | Say "ready" without opening the film |
| 1 | **conspiracy-researcher** (Sonnet) | Finds rare stories, facts, beliefs, unknowns; marks the 3 strangest true facts | `1-facts.md` with links | Pick the exciting version silently |
| 2 | **conspiracy-writer** (Opus) | Writes three opening hooks, keeps the best true one, then the script | `2-script.md`, `lines.json`, `voice.txt` | Joke, or use a claim without a source |
| 3 | **conspiracy-burmese-editor** (Sonnet) | Makes doubtful lines sound like real spoken Burmese | Corrected script | Change a fact or a belief |
| 4 | **conspiracy-critic** (Sonnet) | Judges as a scrolling viewer: hooks, facts, fairness, spelling | PASS or FAIL, at most 5 fixes | Edit files |
| 5 | **conspiracy-director** (Sonnet) | Picture, camera and sound for every line; first picture moves | `3-shots.md` | Use gags; show a belief as proof |
| 6 | **conspiracy-builder** (Opus, low effort) | Models, scenes, subtitles, sound, render in Blender | Check pictures, test film, final film | Break the laptop rules |

- The full files are `conspiracy-*` in the agents folder. Each helper reads this skill first.
- One after another, never two builders. FAIL goes back once for repair; after a second FAIL tell the user honestly what is weak.
- **To save tokens the leader normally does jobs 1 to 6 alone**, using each member's rules above, and calls at most one real helper per video: the critic, once, on the script. Use the others when the user asks or a job is really hard.
- A report is not proof: open the file or picture yourself. Helpers never talk to the user, download, sign in, post or delete.

## Save tokens
- Read only the files and lines you need; search first. Print only needed lines, never full logs.
- Do the task once and well. No repeated polishing, no second review unless a real mistake was fixed.
- One small picture sheet per check, only of scenes that changed.
- Facts, safety and the final film check are never skipped.

## Save the workflow (user: "Yes, every time")
After each accepted video and each rule change: copy this skill to `claude/skill` and the `conspiracy-*` agents to `claude/agents`, check for private details, commit, and push to the PUBLIC repository `cthuhane-thai/trust-me-bro-myanmar` without asking. The user made it public on 2026-12-31, so everyone can read it: workflow files only, no videos, voices, pictures, episode folders, unpublished scripts, personal details, passwords, keys or Facebook numbers. If something private is needed, ask first.

When a rule changes, rewrite the old rule. Never leave the old one in the file with a "wins over" note.

## Future plan: Ollama and PostgreSQL
Planned, not built. The steps are in `PIPELINE.md`, "Future pipeline". Until a step is ticked there, do not depend on either one.
