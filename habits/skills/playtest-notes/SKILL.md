---
name: playtest-notes
description: Turn raw playtest or user-test feedback into sorted, proven fixes. Use when the user pastes or dictates notes from playing or trying their game or app, lists several things that felt wrong, or reports a bug they ran into ("fell through the map", "it didn't work", "feels too fast").
---

# Playtest notes

The user played it, so what they felt is true. Their guess about the cause might not be.

## 1. Sort every note

Number the notes and keep their words. Check the code, the recent changes and other work in progress first, because the notes may describe an older build. Then show one short table:

| # | Their note | Kind | Where it stands |
|---|---|---|---|

- **Bug:** it does something nobody wanted.
- **Feel:** it works, but it's dull, slow, ugly, unclear or too much.
- **Idea:** something to add or change in the rules, often said with "maybe" or "idk". A redesign of what exists is Feel.
- **Praise:** protect this. Say what must not change.

Where it stands, one of these:

- **New**, or **being worked on**.
- **Changed since, not confirmed in the game.** Try it before calling it fixed.
- **Fixed**, and in which build they can see it.
- **Already there.** Then the real problem is that they couldn't find it or it didn't work for them. Check both.
- **Can't tell yet.**

If they sent the same note before, say what happened to it. If the notes are older than the newest build, name the ones worth trying again.

If they asked only for thoughts, give the table and the verdicts from step 4, then stop. Otherwise carry on without waiting, bugs first.

## 2. Bugs: see it, then fix it

1. **Make it happen** the way they did: same place, same clicks, same timing. Try double clicks, leaving halfway, dying during it, and an old save.
2. **Find where it first goes wrong.** Read the real values while it runs. A check that hides the symptom isn't a fix unless that situation is allowed to happen.
3. **Make the smallest change** that fixes the cause. Look for the same mistake elsewhere.
4. **Repeat step 1** on the fixed version. Leave a test behind when one is cheap.

Can't make it happen? Say what you tried and what would help, such as a clip or the red text. Don't ship a guess as a fix.

**Two fixes failed?** Write down the one thing both took for granted, and test that before trying a third.

## 3. Feel: find the moment

Name the exact moment and what the player sees and hears then. Turn the feeling into a cause you can point at: no pause before the payoff, too many sounds at once, the background brighter than the hero. Change the biggest cause, then compare before and after from the same spot.

If two directions are both good, make both quickly and let them pick.

## 4. Ideas: an honest verdict

For each new one: **yes**, **later** or **no**, with one reason about fun, weighed against time and bug risk. Say no when it's a no. Build a yes now only if it's small and easy to undo. Anything that changes the core loop, prices, odds or saved progress waits for their go-ahead.

## 5. Report by number

Same numbers, plain words: what changed for the player, and how it was checked. Seen in the game, passed a test, and only read in the code are three different claims. End with which build to open and the two or three things worth trying first.

Use the project's own `verify` skill before calling anything done.
