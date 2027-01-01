# K-Stack

**Say it, build it.** Describe it in your own words. Get real work back.

Skills for building what you want to build! Made for AI agents, and for people who know what they want but not the technical words for it. A skill is a folder with a set of instructions your agent reads when a job calls for it.

There are two sets:

- **[Say It, Build It](#say-it-build-it)** takes an idea in plain words to a finished, checked result.
- **[Habits](#habits)** keep the work going well while you're in the middle of it.

## Say It, Build It

| Skill | You bring | You get |
|---|---|---|
| [jargon-translator](say-it-build-it/jargon-translator/skills/jargon-translator/SKILL.md) | "It keeps sliding after I let go" | The proper term, plus a prompt or report that uses it |
| [project-creator](say-it-build-it/project-creator/skills/project-creator/SKILL.md) | One goal | A finished, tested result, with ideas you didn't think to ask for |
| [art-director](say-it-build-it/art-director/skills/art-director/SKILL.md) | Something that should look great | Models, sites, screens or animations designed from real references |
| [verify-anything](say-it-build-it/verify-anything/skills/verify-anything/SKILL.md) | Something you made | What works, what's broken, and what couldn't be checked |
| [taste](say-it-build-it/taste/skills/taste/SKILL.md) | "Learn my taste" | A private file of what you like, so you don't have to explain it every time |
| [level-up](say-it-build-it/level-up/skills/level-up/SKILL.md) | "Level up on sound design" | A tested playbook on one subject, with a short card every later project can use |

**They work as a crew.** Project creator is the director. It works out what you're making, then calls on only the skills that job needs, from both sets. A website doesn't pull in sound design. It reads short cards first and opens a full playbook only when it's stuck, so it doesn't research everything on every job.

You can also use any skill by itself.

### jargon-translator

Turns plain descriptions into precise terms for games, software and medical wording.

> **You:** My character still slides after I let go of the stick, and in some games you can still jump just after leaving a ledge. I want that.
>
> **It finds:** low deceleration (the slide) and *coyote time* (the late jump), then writes a prompt a coding agent can act on.

It asks when two terms could fit, and marks missing details as `[not specified]` instead of guessing.

It also sorts long, thinking-out-loud notes into orders, maybes, questions and praise, and turns feelings like "make it cooler" into causes someone can fix.

**Medical wording:** it rewords what was reported. It does not diagnose, and a qualified clinician must review the result. Don't put patient names or other identifying details into an AI tool unless your workplace has approved it.

### project-creator

Turns an idea into finished work, with a team you can watch. It protects the core of your idea and plays freely with everything around it.

1. **Sizes the job.** Small things stay small. Bigger ones get a team.
2. **Builds a strong first version** from your exact words, and shows it to you early.
3. **Dreams.** It lists features you might love but didn't ask for, and builds the best few.
4. **Sends in fresh eyes.** A critic tries to break it while a fact checker opens the sources.
5. **Fixes what they prove,** and ships the new version only if it beats the first.
6. **Shows you the team:** who is doing what, on which model, with before and after.

Each job goes to the model that suits it: Opus builds and critiques, Sonnet checks facts, Haiku finds and sorts.

It may invent ideas, never facts, sources or test results. It is told to ask before spending, publishing, sending or deleting.

**Does it beat a plain prompt?** Sometimes, and we kept the losses in. Two AI judges per row scored out of 60 without knowing which was which. Same request each time.

| Request | Version | With | Without | Judges chose |
|---|---|---|---|---|
| "What to cook tonight" phone page | Sized to the job | 52, 51 | 45, 44 | The skill, both |
| 4-week coding club kit | Team planned up front | 45, 48 | 50, 47 | Plain, both |
| Same kit, after fixes | One builder, more coverage | 43, 45 | 50, 48 | Plain, both |
| Pressure washing business kit | Build first, then critique | 47, 48 | 39, 40 | The skill, both, about 90% sure |

The losses are why it now builds first and critiques after. Read these as a good sign, not proof:

- Each row is one run, judged by AI.
- In the last row, the judges saw the kit just before one small final change.
- The scoreboard for longer projects had one trial run, on a real game, and was reworded afterwards.
- The newest parts (dreams, first look, team board, trying quick versions side by side, rechecking critics, and calling on the other skills) have not been tested against a plain prompt yet.
- On bigger jobs it uses roughly 3 to 4 times as much as a plain prompt, and takes longer.

**Examples from the first version.** Both came from the same request: *"make me an app that helps me wind down at night. i always end up scrolling til 1am. i want it to feel like someone's turning the lights off for me, not another habit tracker that guilts me"*

- [With the skill](examples/lights-out-with-skill.html): you're in your own bed, watching the hall go dark.
- [Without it](examples/lights-out-without-skill.html): a charming dollhouse, seen from outside.

Judges preferred the skill for that app (3 of 3) and for a hot sauce business plan (2 of 2). The app result was flattered, because the skill's text then held a similar example, since removed. An earlier game is [here](examples/lighthouse-game.html).

### verify-anything

Checks that work does its job by using it the way a real person would. Reading it over doesn't count.

It covers apps, code, plans, research, numbers, documents, designs, skills and how-tos. For each one it sets a pass or fail finish line, tries to break the work, and says plainly what it couldn't check. If a project has its own `verify` skill, it uses that first.

> **You:** Is this plan right?
>
> **It finds:** the demo and the text-message registration are set for the same week, but approval can take weeks.

In one self-test it found mistakes planted in a plan, a table, a script, a guide and an email. The tester planted them itself, so that is weak evidence. For medical, legal, money or safety work, have a qualified person check it too.

### taste

Learns what you like from what you've already said and chosen, so you don't have to explain it every time.

It asks first, then reads the messages you typed in one project's past Claude Code chats, along with the question or offer you were answering. It looks for reactions, such as the option you passed over or the thing you sent back, and keeps the ones a stranger would have guessed wrong. Then it drafts a short card of rules, how you decide, and a list of real moments to compare new choices with. Nothing is saved until you say it sounds like you. It learns from whoever runs it: nobody else's taste comes with it.

> **You:** Which parts of my taste file need my updated thoughts?
>
> **It asks:** a few short questions, each with its best guess, and changes the file only after you answer.

**Your file is private.** It's saved in `~/.claude/taste/`, outside your project and Git. The script that gathers your messages uses no network and hides emails, phone numbers and most keys and passwords. Claude does read those messages, the same as anything you type to it.

**Does it work?** Better than before, but not proven. We rebuilt it in January 2027 and tested it on 36 choices one person made later. Each guesser had to say what the person would say, and two graders scored them without knowing which was which:

| Guessing with | Score |
|---|---|
| No file | 41% |
| A file from the old version | 41% |
| A file from the new version | 47% |

That gap is small enough to be luck. It's two files per version, one person and one project, and a few instructions were reworded after the test. An easier version of the test, with answers to choose from, was thrown out because guessers with no file got about 9 in 10 right. So treat the file as a helpful hint, and keep asking about anything that matters.

### level-up

Studies one subject properly, once, so later projects don't start from zero.

It looks at the best real work, the fundamentals, what the makers say and what failed. It keeps only sources that show results, and saves a playbook with a card of at most 10 rules on top. Then it does a small job with and without the card. If the card doesn't help, it doesn't go on the shelf.

> **You:** Level up on menu sounds, then teach the sound team.
>
> **It makes:** a playbook in `~/.claude/playbooks/`, and gives the team only the card they need.

It's new and has not been tried on a real subject yet. It uses a lot, so it runs before a project, never in the middle of one. No playbooks come with it.

### art-director

Makes visual work from real references instead of memory. For game models, websites, app screens, animations and graphics.

It opens real photos and strong work in the same field, notes what it would have got wrong, decides on a look, then builds from big shapes to small detail while comparing against the references. It takes principles, never someone's design or character.

**Does it beat a plain prompt?** Usually, but not by a landslide. One AI judge per row scored out of 50 without knowing which was which. Same request each time.

| Request | With | Without | Judge chose |
|---|---|---|---|
| Three models for a cozy fishing village game | 40 | 33 | The skill, clear gap |
| Homepage for a late night ramen shop | 43 | 38 | The skill, clear gap |
| 10 second loop of a lighthouse keeper's dog | 43 | 32 | The skill, clear gap |
| Habit app for people who hate habit apps | 42 | 39 | The skill, tiny gap |
| Swamp boss monster | 35 | 36 | Plain, narrowly |

![Eight 3D renders. Top row, plain prompt: bait shop, boat, pelican, swamp boss. Bottom row, the same four with the skill.](examples/art-director-3d-comparison.jpg)

Read these as a good sign, not proof:

- Each row is one run and one AI judge.
- The boss had the more original idea but weak legs and wings. The skill was changed after these tests to fix that, and the changes have not been tested.
- The outside critic step was not part of these tests, and neither were the newer rules on comparing versions and blind judging.
- It uses roughly 3 times as much as a plain prompt, and takes longer.

## Habits

| Skill | Say something like | What it does |
|---|---|---|
| [playtest-notes](habits/skills/playtest-notes/SKILL.md) | "I fell through the map, and the sound is off" | Numbers every note, makes bugs happen before fixing them, gives ideas an honest yes, later or no |
| [worth-it](habits/skills/worth-it/SKILL.md) | "What if we added pets, is that worth it?" | Checks what you already have and decided, runs the smallest test, then says yes or no and why |
| [swarm-it](habits/skills/swarm-it/SKILL.md) | "Swarm it" | Runs a few agents at once, checks their work and brings back one answer |
| [keep-going](habits/skills/keep-going/SKILL.md) | "Going to bed, finish this" | Works safely on its own and leaves something you can open, even if usage runs out |
| [catch-me-up](habits/skills/catch-me-up/SKILL.md) | "What's the holdup?" | A short, plain answer about where things stand |
| [never-again](habits/skills/never-again/SKILL.md) | "I already told you" | Makes a repeated mistake impossible where it can, instead of only writing it down |

These are new. In one check on 18 short messages, their descriptions mostly led to a sensible pick. playtest-notes had one partial trial run and was corrected afterwards. worth-it is partway through a blind test against plain Claude on 10 ideas, where it only wins if both AI judges pick it. So far it has won 5 and lost 3, with 2 still to run. The goal is 7 wins, so it has not proven itself yet. It lost when it built too much, or handed over something that wasn't ready. The others have not been tried on a real job yet.

## Install

**Claude Code:**

```
/plugin marketplace add Repeakme/kstack
/plugin install say-it-build-it@kstack
/plugin install kstack@kstack
```

Install either set or both.

**Claude app:** download this repo, zip the folder of the skill you want (for example `say-it-build-it/project-creator/skills/project-creator`), and upload it where you manage your skills.

**Cursor, Codex and others:**

```bash
npx skills add Repeakme/kstack
```

Then ask in your own words, or name the skill: "project creator: build me a study app".

## Add a skill or a word

Know a plain phrase that should map to a proper term? Open an issue with the phrase, the term, and anything it is often confused with. Please leave out real patient or customer details.

Skills that turn an idea into a result go in `say-it-build-it/<name>/skills/<name>/SKILL.md`. Ways of working go in `habits/skills/<name>/SKILL.md`. Put a name and a one-line description of when to use it at the top, and add it to `.claude-plugin/marketplace.json` if it belongs to Say It, Build It.

## Credits

The habits, and later additions to the other skills, borrow ideas from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan ([MIT](habits/LICENSE-pstack)), written in our own words. The first project-creator was also informed by pstack, [Superpowers](https://github.com/obra/superpowers) by Jesse Vincent, [Addy Osmani's agent skills](https://github.com/addyosmani/agent-skills) and [Opus 5.6 guide](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), and Anthropic's posts on [multi-agent research](https://www.anthropic.com/engineering/multi-agent-research-system) and [long-running app building](https://www.anthropic.com/engineering/harness-design-long-running-apps). The current version also draws on Anthropic's guidance on [when to use multi-agent systems](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them) and [writing skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices), and a [study of when subagents help](https://arxiv.org/pdf/2609.19759). This is an independent project, not affiliated with any of them.

## License

[MIT](LICENSE)
