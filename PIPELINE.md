# Funny Conspiracy Myanmar: project pipeline

Models and movement made in Blender, films made in Unreal Engine 5.9. Started 2026-12-28.
**User's rule, 2026-12-28: make the video directly; the user checks only the finished video. Every "YOU" below is now Claude's own check, except posting, deleting, downloads and sign-ins.**
Tick a step only when its check has passed. **YOU** means the user must say yes before we go on.

## The idea: 3D stickmen on "The Mystery Table" (chosen by the user 2026-12-28; look not approved yet)

**Style:** 3D stickman explainer. Every person is a simple 3D stickman, told apart by colour and one prop. One stickman rig is reused for all of them.

Every story happens on one table, as a small toy world. A map lies on the table, and rivers, boats, people and buildings pop up from it while the voice explains.

- **The detective:** a small, silent stickman detective stands on the table and reacts to the jokes: a slow look at the camera, a facepalm, walking away. The detective never speaks, so no mouth animation is needed.
- **Punchlines:** each one gets its own visual joke, such as a quick zoom, a sudden stop, a stamp with a Burmese word, or a prop falling over.
- **Fact, belief, joke:** three coloured cards, so viewers always know which is which. Green = fact, yellow = belief. Jokes get no card, only the detective's face.
- **Why this suits us:** one small place is light enough for the 4 GB graphics card, and the table, detective, lights and cards are used again in every episode. Only the story props are new.

## Assets (decided 2026-12-28)

- **Fab:** ordinary props. Claude chooses them from the script and lists them in `FAB_ASSETS.md`; the user does not have to choose. Only assets that need no credit (Fab Standard License, never CC-BY) and are not marked No AI. Free first, license noted, ask once before downloading the list.
- **Blender:** the detective, the main story object and the joke props.
- **MetaHuman:** the user is interested. Claude recommends not using it in Episode 1 (style, 4 GB graphics card) and testing one invented host later. Not decided by the user yet.

## The AI team

The skill `/funny-conspiracy-myanmar` is the leader. It calls the helpers in order: researcher (B2) → writer (B3) → critic → voice (B4, leader) → director (B5) → builder (B6 to B12) → critic → leader (B13, B14). The user talks only to the leader.

## Daily plan (user's goal, 2026-12-28)

**4 videos a day: 2 about Burmese stories and 2 about global stories. All are spoken in Burmese.**

How to reach it (Claude's proposal):
1. Finish Episode 1 and get the voice and look approved.
2. Build the reusable kit. Measure how long one episode really takes on this laptop.
3. Make 1 Burmese + 1 global video a day, then go up to 2 + 2 when quality holds.
4. Work in batches: 4 scripts together, 4 voices together, one listening round for the user, then build and render one at a time.

Every video keeps the same checks: facts with sources, the critic, the user's yes on the voice. Never post for the user.

Topics: see `TOPICS.md`. The user prefers rare stories.

## Part A: set up once

- [ ] A1. **Voice:** test VoxCPM2 with a male Burmese voice. Check: natural Burmese, free, allowed for monetized videos. **YOU listen and say yes**
- [ ] A2. **Look:** one still picture of the table, stickman detective and cards. **YOU approve the look**
- [ ] A3. **Page:** which Facebook page and logo. **YOU tell me**
- [ ] A4. **Unreal project:** create `E:\FunnyConspiracy59` in 5.9, with light settings for the graphics card. Check: opens and renders one test picture safely
- [ ] A5. **Kit:** one stickman rig with about 12 reusable moves, the detective, table, map, cards, arrows, stamps, lights. Check: pictures from the front, side and close up
- [ ] A6. **Burmese text tool:** makes titles, cards and subtitles as pictures. Check: every letter is correct

A2 can start only after A1 is approved.

## Part B: every episode

| Step | Work | Tool | Check |
|---|---|---|---|
| B1. Topic | Offer 3 topics, or use the user's | Text | Fits the fact and joke rules |
| B2. Facts | Collect facts with links | Web | Every claim has a source |
| B3. Script | Burmese script, a punchline every 6 to 8 seconds, one running joke | Text | 3 to 4 minutes, about 2,600 to 2,900 characters |
| B4. Voice | Record and measure the timing | Free voice | **YOU listen and say yes** |
| B5. Shot list | One picture idea for each line, one visual joke for each punchline | Text | No line without a picture |
| B6. Props | Choose ordinary props from the script, build the special ones | Fab, Blender | Look right beside the detective |
| B7. Scene | Put the props on the table, animate the pop-ups and reactions | Unreal | Still pictures, checked in order |
| B8. Cameras | Vertical shots, a new view about every 3 to 5 seconds | Unreal | Movement matches the voice |
| B9. Sound | Voice, light music, effects, short silence before punchlines | Unreal | Every word is clear |
| B10. Subtitles | Burmese, timed to the voice | Picture tool | Easy to read on a phone |
| B11. Test video | Small, quick version | Unreal | Fix mistakes here, not in the final |
| B12. Final | 1080 x 1920 MP4 | Unreal | Length, loudness, spelling, logo |
| B13. Post | Burmese caption, cover text, first comment | Text | **YOU approve and post** |
| B14. Clean up | List the used files and their size | Folder | **YOU say yes before anything is deleted** |

After B4, Claude does B5 to B12 without asking, once the look (A2) is approved.

## Files

- Episodes: `E:\claude idea folder\conspiracy-burmese\01 Dhammazedi Bell`, `02 ...`: script, voice, final video
- Unreal project and test renders: `E:\FunnyConspiracy59`
- Voice model: `E:\VoxCPM2`

## Safety

- Only one Unreal editor open at a time. If Wild Nest is open, wait; never close it.
- Do not create voices with VoxCPM2 while Unreal is rendering.
- Lumen and virtual shadows stay off.
- Never open a 5.8 project in 5.9.

## Episode 1: The lost Dhammazedi Bell

- [x] B2. Facts checked: `01 Dhammazedi Bell/1-facts.md`
- [x] B3. Full script APPROVED by the user 2026-12-28 (`2-script.md`, `voice.txt`, about 89 seconds). Do not change lines without asking
- [ ] B4. Voice: Thiha version is only a test; VoxCPM2 version still to be made and approved

First picture ideas:
- **Size:** 60 toy elephants squeeze onto one side of a scale, with the bell on the other.
- **The plan:** De Brito measures the bell while everyone else prays.
- **The raft:** one worker raises a hand, then sits at the very front.
- **The sinking:** the raft goes down slowly while the detective covers their eyes.
- **Ending:** Mom's slipper lands on the map, exactly on the spot nobody searched.

The pagoda and the bell are always shown with respect. The joke is on the thief.

## Render rules for this laptop (user asked 2026-12-28)
Laptop: Ryzen 7 6800HS (8 cores), RTX 2050 with 4 GB, 31 GB RAM.
- Output 1080x1920, 30 frames a second. Test pictures at 540x960 first.
- Lumen, ray tracing, virtual shadows and Nanite off. Simple toon materials, few lights, only 1 or 2 with shadows.
- Textures 1K, 2K only for close-ups. Streaming pool about 1500 MB. Load only the props the scene needs.
- Render in parts of about 20 to 30 seconds, saved on E:, then join them. A failed part is rendered again alone.
- Keep graphics memory under about 3.3 GB. Do not start with less than 8 GB of free memory or 20 GB free on E:.
- Use a copy of `safe_render.ps1`: it stops on a crash, a driver error or nearly full memory. Also stop if the graphics card stays above 87 C.
- One heavy job at a time: never render while Blender renders, a voice is being made, or another project's Unreal is open.
- Measure one 5 second part first, then work out the time for the whole video from it.

## Funny pictures rule (user asked 2026-12-28)
The cartoonist and animator (the director and the builder) must be as sarcastic and funny as the writer, always starting from the script.
- Read the whole script first, and know why each joke is funny before drawing or animating it.
- Every joke row gets its own visual joke that adds something. Do not just show what the voice says.
- The silent detective reacts like a tired, sarcastic person: slow blink, side-eye, long stare at the camera, a small shrug.
- Timing: set-up, a short stillness, the funny picture on the punchline word, then hold it about half a second.
- Use contrast (a serious pose with a silly thing), background jokes, and running jokes that grow each time.
- The same limits as the script: no picture jokes on religion, sacred objects, ethnic groups, real victims or living private people.
- Check: with the sound off, the scene should still make someone smile.

**Status 2026-12-28 01:37:** kit, texts and S01 to S03 test done and checked in Blender (0.2 s a frame at 1080x1920, about 21 minutes for the whole film). All five scripts ready.

**Decision 2026-12-28 (newest, wins over older Unreal lines):** the user chose Blender for the final render of the stickman videos. No Unreal project is needed for them. Unreal 5.9 only if a later video needs big realistic scenes.

**Ready to post (user asked 2026-12-28):** every finished video goes to `E:\claude idea folder\conspiracy-burmese\READY TO POST\<episode>\` together with `facebook post.txt` and `first comment.txt` (sources). Only finished, checked videos go there. Never post for the user.

**Voice decision 2026-12-28:** VoxCPM2 works in Burmese (words matched the Thiha guide in 6 of 6 test lines, similar speed). Use `tools/vox_voice.py` with the fixed host voice `E:\VoxCPM2\voice\host.wav` for ALL episodes, so the host always sounds the same. First make the Thiha guide with `human_voice.py` (only for checking). Claude cannot hear it; the user hears it first in the finished video.

**HANDOFF 2026-12-28 03:45 (usage limit reached) - Episode 1, what is left:**
1. Voice: `tools/vox_voice.py` was at 48 of 54 lines, all passed; it finishes alone and writes `final voice.wav/.srt` in the episode folder (log `E:\VoxCPM2\test\bell.txt`). If it stopped, run it again; it skips finished lines.
2. All 45 shots are animated and looked at in the sheets. Small fixes left: S32 thought cloud covers the yellow card; S36 subtitle has 3 lines; S17 river label cut at the edge; check the S05 pagoda spire is not covered.
3. Switch timing to the final voice (`kit/times.py`, then `cards1.py`, then the sound mix), then `build/render_parts.ps1 -Width 540`, look at the film, then `-Width 1080`. Joining is untested.
4. The script refuses to run while ANY Unreal is open. An idle editor of the user's (YangonCartoonHouse) is fine if at least 8 GB is free: relax that check, never close the editor.
5. Final checks (length, loudness, text, sync), then copy the MP4 to `READY TO POST\01 Dhammazedi Bell\` and tell the user.

**Order (user, 2026-12-28):** when the bell video is finished and in READY TO POST, start Episode 2 (Metal From The Sky) directly: guide voice, shot plan, final voice, animation, render, checks. No need to ask.

**Clean-up (user, 2026-12-28):** after EVERY finished video, remove the files it no longer needs, to save storage. Do it after the user has watched the video and is happy: show the list and size in a short message, get a yes, then delete. Remove: render parts, test films, frame sheets, voice line files, test voices. Keep: the final video and posts in READY TO POST, script, facts, shot list, the shared `kit`, the host voice, tools and `E:\VoxCPM2` (needed for the next videos).

## Joke rule 2 (owner's feedback, 2026-12-28; wins over older joke rules)
The owner said the jokes are not really funny: words, voice and pictures. From several samples they chose the STRONG ROAST style:
"မိုးပေါ်က သံပိုက်ကြီး ကျလာတယ်။ လူတွေ ပြေးကြတယ်။ ဟိုဘက်ကို မဟုတ်ဘူး။ သံပိုက်ဆီကို။ ဖုန်းကိုင်ပြီးတော့။"
- Roast people's behaviour in the story (habits, bosses, experts, the viewer, the host). Short spoken sentences, a turn, then one more hit (tag). Build 2 or 3 hits on one idea before the next fact.
- Written in Burmese first, the way friends tease each other. Not translated English jokes, not polite teacher tone, no single weak joke after every fact.
- Old limits stay: no roast of religion, ethnic groups, real victims or living private people.
- The voice must act: surprise, teasing, dry disbelief, pause before the hit. Not flat reading.
- Pictures exaggerate the roast; never only show the words.
- Before a full voice recording, the owner hears a short sample of a new style.

## Burmese first rule (owner, 2026-12-28)
"Be more Burmese", with a more Burmese accent in the voice, and a team member who is an expert in Burmese language, jokes, roasting and trends. New step: writer -> **conspiracy-burmese-comedian** -> critic -> voice. No script is recorded before this step.

## Host voice (owner's choice, 2026-12-28; replaces host.wav)
**Voice C** = `E:\VoxCPM2\voice\host_C.wav` for ALL videos. Record with `tools\act_voice.py "<episode>" "final voice"` (VoxCPM2 env python). It reads `<episode>\lines.json`: a list of [kind, acting note, pause after, loudness, Burmese text]. The approved sound and roast style is `voice-test\roast2\new opening - voice C.wav` and its lines.json.

## Do not go back (owner, 2026-12-28: "do not change to previous ones")
- Never go back to the old host voice or the old joke style. Voice C and the strong Burmese roast stay for all new videos.
- Leave the finished bell video (Episode 1) as it is. Do not remake it unless the owner asks.

## Three kinds of videos (agreed 2026-12-28)
1 Strange stories from Myanmar, 2 strange stories from the world, 3 mysteries of daily life. Post one of each, compare shares and watch time, make more of the winner. Order now: Episode 2 (metal cylinder), then Episode 6 (the friend who borrowed money), then one world story.

## Main kind: STRANGE STORIES (owner, 2026-12-28: "strange stories are good for us")
This wins over the order above. Order: Episode 2 (metal cylinder), Episode 3 (ghost ship), Emu War (facts not checked yet), Episode 5 (meat rain), Episode 4 (city that does not exist). Episode 6 (borrowed money): script is kept, video later as a test. More ideas to check: dancing plague 1518, TV signal hacker 1987, "Wow!" signal 1977.

## Page name and logo (2026-12-28)
Owner suggested "Trust Me Bro"; page name proposed: **ယုံပါ ဘရို - Trust Me Bro Myanmar** (owner went on to the logo; not yet checked if the name is free). Logo made in Canva (design DAHfCDd0YdY), file `READY TO POST\Page logo\yone par bro logo.png`.
Cover: Canva design DAHfCADwEn4 page 2 (page 1 is an old draft), file `READY TO POST\Page logo\yone par bro cover.png`, 1640x720, safe for phone and computer.

**Sign-off line (owner's own words, 2026-12-28):** every next video ends with the host saying "ငါ ပြောပြမယ်။ ယုံပါ ဘရို။" (I will tell you, trust me bro), with the red "ယုံပါ ဘရို" sign. Also the small line on the page cover. Added to Ep 2 (line 62) and Ep 3 (line 66). Not in Ep 1 (finished, leave it).

## Follow clip (every video, before the sign-off)
Every episode has a short follow request just before the last line. Say "press the button" (ခလုတ်လေး နှိပ်ထားဦးနော်), show a big Follow button; do not let the voice say ဖော်လို (it can sound rude). Reuse S54 of Episode 2, with a new joke each time.
Episode 2 finished 2026-12-29, waiting for the user's opinion.

## STYLE CHANGE: SERIOUS EXPLAINER (owner, 2026-12-29; wins over EVERY joke, roast, flirty and funny-picture rule above and in the agent files)
Owner about the finished Episode 2: the jokes are useless; "let do this conspiracy theory like the serious explainer", "not funny one".
- No jokes at all: not in the words, the voice, the pictures, the sounds or the Facebook post.
- Calm, mysterious documentary storyteller: hook, what happened, what people believed, the clues, what experts say, what is still unknown, quiet ending.
- Same host voice (Voice C), acted serious: run act_voice.py with the environment value CALM=1. Same fact rules, about 1 minute (62 to 70 s, about 15 lines; user 2026-12-29, replaces 3 to 4 minutes everywhere in this file), plain follow request, and the sign-off line.
- Pictures: same stickmen and table, but serious: no gags, funny props, hearts, confetti or silly faces. Darker mood, slow camera, clear maps and diagrams.
- Skip conspiracy-burmese-comedian. Check Burmese wording and facts with conspiracy-critic, told that jokes are not wanted.
- Remake Episode 2 in the folder "02 Metal From The Sky - serious". Then the ghost ship and later videos the same way; their joke scripts must be rewritten first.

**Serious voice approved (owner, 2026-12-29: "Use this voice"):** Voice C with calm notes and CALM=1, as in `voice-test\serious\serious sample - voice C.wav`. Use it for all next videos.

## Now (2026-12-31)
- Serious only, with hooks: see HOOKS AND KIND in the skill (copy in `claude/skill`).
- This folder is a git repository for the workflow only. After each accepted video or rule change: copy the skill and the six conspiracy agents into `claude/`, then commit.
- `tools/vox.py` is a copy; the working one is `E:\VoxCPM2\vox.py`.
- The scene code of episodes 1 to 7 (`build2`: shotkit, props1, cards1, light, story1, shots, sound2, rebuild, queue, render_parts) was deleted with the episode folders. Rebuild it for episode 08, put the shared parts in `kit/` and commit them.
- Laptop rules (heat, breaks, one heavy job, night): see the skill. `render_parts.ps1` must call `kit\cool.ps1 -Break -Long` after each part when it is rebuilt.
