---
name: keep-going
description: Run long work safely while the user is away, and leave a clean stopping point when usage runs low. Use when the user leaves you working alone ("going to bed", "keep going until it's done", "don't stop"), when a usage limit is close or has just reset, or when they ask to pause safely. Not for a plain "continue" on a short task.
---

# Keep going

The user should come back to something that works, and know in one minute what happened.

## 1. Before they leave

Say in a few lines, without waiting for an answer:

- **Done means:** checks that can pass or fail. "Work on it for four hours" isn't one. If they gave none, choose them and say so.
- **First:** what gets finished if there's only time for one thing.
- **Will wait for you:** whatever needs their yes.

"Keep going" covers the task they gave you, and changes that are easy to undo. It never covers spending, publishing, pushing, deleting, changing prices or odds, or passing a stop they set, such as "show me the scores first". Put those on a list and go on with something else.

## 2. The loop

1. Make one change that moves a check forward.
2. Check it on the real thing.
3. Better: keep it. Not better: take out your own change, and nothing else.
4. Write one line in the log.

- Finish one thing before opening the next. Three finished beats ten started.
- After two failed tries, write down what both took for granted and test that.
- Several tries without progress: change the approach, not the goal. Never lower "done" to reach it.
- Truly stuck: write up why, then take the next item.
- Before touching a file with changes you didn't make, find out whose they are.

## 3. The log

Use the project's progress file if it has one, such as `docs/PROGRESS.md`. Otherwise make `run-log.md`. One line per decision:

`time | what I did | why | proof (test, picture, file) | kept or dropped`

Only add lines. If one was wrong, add a new line that says so.

## 4. Before a limit, or when asked to pause

Limits stop everything at once, without warning, so do this at each milestone and not just at the end:

1. Finish or back out of the current step. Start nothing new.
2. Leave a version they can open and try without you, and check that it opens. Anything they watch must run on its own.
3. Write the note: done, half done, next step, decisions, files touched, what agents were doing.

Leave work uncommitted unless they allow commits, and say so in the note.

## 5. Coming back

Read the note and the log, then check them against the files. Continue from the next step. Don't redo finished work, and don't trust "done" without opening it.

When the user returns, start with what they can try now and what waits for them. Then say honestly what didn't work and what's unproven.
