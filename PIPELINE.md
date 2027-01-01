# Trust Me Bro Myanmar (page ယုံပါ ဘရို): status and future plan

Rewritten 2026-12-31. How a video is made (style, hooks, voice, look, laptop rules, 13 steps) is in the skill `/trust-me-bro`; the copy is `claude/skill/SKILL.md`. This file holds only the status and the plan. Old versions are in the git history.

## Finished videos (in READY TO POST)
Metal From The Sky, Ghost Ship, Meat Rain, City That Does Not Exist, Emu War. The user posts them and says the serious ones do well on Facebook.

## Next videos, in this order (approved by the user, 2027-01-01)
| Episode | Kind | Status |
|---|---|---|
| 08 Nga Mauk Ruby | Myanmar | finished and accepted 2027-01-01 |
| 09 Buried Spitfires | Myanmar | finished 2027-01-01, waiting for the user to accept it |
| 17 Man From No Country | World, rare | next: script ready, checked by the critic |
| 14 Dinosaur Tail in Amber | Myanmar, rare | script ready, checked by the critic |
| 18 Village That Fell Asleep | World, rare | script ready, checked by the critic |
| 16 Sea Children of Myeik | Myanmar, rare | script ready, checked by the critic |
| 10 Hacked TV 1987 | World | script ready |
| 15 Stolen Walls of Bagan | Myanmar, rare | script ready, checked by the critic |
| 11 Wow Signal | World | script ready |
| 13 Ramree Crocodiles | Myanmar, rare | script draft: open the sources, critic |
| 12 Lake of No Return | Myanmar, rare | last, weaker story; script draft: open the sources, critic |

The user's goal (2026-12-28) is 4 videos a day, 2 from Myanmar and 2 from the world. With the laptop rules the real speed must be measured first; quality and the laptop come before the number.

Voice tool: the working file is `E:\VoxCPM2\vox.py`; `tools/vox.py` is a copy.

# Future pipeline: Ollama and PostgreSQL (plan, nothing built yet)

## What each part does
- **Claude:** decides the story, writes and checks the Burmese script, builds the scenes, makes the final checks.
- **Ollama** (free AI on the laptop, offline): small routine jobs that use up Claude tokens today.
- **PostgreSQL** (database on the laptop): the memory of the project: topics, facts, sources, scripts, scenes, render times and Facebook results.
- **Voice C and Blender:** stay as they are.

```
topic ideas -> PostgreSQL -> Ollama sorts, tags, finds repeats -> Claude chooses and checks facts
     ^                                                                    |
     |                                                          script -> voice -> Blender -> video
     |                                                                    |
Facebook results (user gives the numbers) <------- user posts <------------
```

## Already on the laptop (looked up 2026-12-31)
- PostgreSQL 18, running. Our own database is not created yet.
- Ollama with qwen3:4b, llama3.2:3b, deepseek-r1:7b, qwen2.5-coder:7b and nomic-embed-text. No new download is needed to start.

## Jobs for Ollama
| Job | Model to test first | Limit |
|---|---|---|
| Tag and sort topic ideas, find repeats | qwen3:4b, nomic-embed-text | Work on the English text |
| Short English summary of a source page | qwen3:4b | Claude checks every fact against the real source |
| Draft of the clean-up list, log summary, first comment with sources | llama3.2:3b | Claude checks it |
| Final Burmese script or fact check | none | Stays with Claude: small models are likely weak in Burmese and can invent facts |

The graphics card has 4 GB, so a 4b model should be the comfortable size; 7b will be slower. **Ollama counts as a heavy job:** never together with the voice, Blender or Unreal, and `kit\cool.ps1` must learn to see it.

## Database `trustmebro` (tables)
| Table | Holds |
|---|---|
| topics | title, Myanmar or world, status, strangest fact, score |
| facts | topic, claim, fact / belief / unknown / do not use, how sure |
| sources | link, title, date read, which facts it supports |
| episodes | number, topic, script version, length, status, video path |
| lines | episode, row, Burmese, English, job (hook, question...), seconds |
| assets | models, scenes and pictures we can use again, with file path |
| jobs | voice and render runs: start, end, heat, result |
| results | episode, date, views, average watch time, shares, comments, followers |

Videos, voices and pictures stay as files; the database keeps only their paths.

## Steps (each one is useful alone; tick only after its check)
- [ ] F1. **Database:** create `trustmebro` and the tables. Check: the 4 ready scripts and their sources go in and come out the same. *The user types the database password themselves.*
- [ ] F2. **Job log:** voice and render write times and heat to `jobs`. Check: we can say how long one video really takes.
- [ ] F3. **Ollama test:** 10 real small tasks with qwen3:4b and llama3.2:3b, beside Claude's answers. Check: use only the tasks where at least 9 of 10 are right.
- [ ] F4. **Topic finder:** new ideas are tagged by Ollama and compared with old ones. Check: it finds a repeated topic that we put in on purpose.
- [ ] F5. **Results:** the user gives the Facebook numbers of each video (typed or a screenshot). Check: a simple table of which hooks and kinds do best, after at least 10 videos.
- [ ] F6. **Night line:** one queue makes voice, check, film, one after another, with the laptop rules. Check: one full night without help, and it stops safely on an error.
- [ ] F7. **Learn from results:** the next topics and hooks are chosen with the results. Claude still checks facts, and the user still accepts each video.

## Safety
- The database listens only on this laptop. No password or key in any file, script, chat or in git.
- The public GitHub repository gets only the table plan and scripts, never the data.
- Backup of the database to E: once a week, when F1 is done.
- Ollama text is a draft, never a source. Nothing it writes goes into a video unchecked.
- No automatic posting. The user posts.
- Ask before any new download, such as another model or a database add-on.
