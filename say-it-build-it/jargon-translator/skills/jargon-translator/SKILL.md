---
name: "jargon-translator"
description: "Use when the user describes something in plain or visual words and needs the proper technical term, an agent-ready prompt, or professional report wording (coding, games, medical)."
---

# Jargon translator

Turn everyday or visual descriptions into precise professional terms, then use those terms in a prompt or report. The user should never need to know the term first. The glossaries below are seeds, not limits: use field knowledge for anything not listed.

## Steps

1. Identify the field and the output wanted: a term, an agent prompt, or report text.
2. Work out what the user is describing: what they see, when it happens, and what they expected instead.
3. Choose the most specific term the description supports. Do not add details they did not give.
4. If two terms fit and the choice changes the work, ask one plain-language question that separates them ("Does the character slide after you let go, or does it react late?"). Otherwise choose, and state the assumption.
5. Show the mapping briefly: their words -> term -> short meaning. Then give the output.
6. If the user corrects a mapping, use the correction from then on in the conversation and offer to add it to this skill.

## Agent prompts

Include only what is known, and mark unknowns as things for the agent to find out:

- Goal: the outcome, in proper terms
- Context: engine, language, framework, relevant files
- Current behavior and expected behavior
- Reproduction steps, for a bug
- Constraints: what must not change
- Done when: checks that can be verified
- Original wording: the user's own description, so a wrong translation can be caught

Split unrelated problems into separate tasks. Say which can run in parallel and which depend on another. A suspected cause is a hypothesis for the agent to test, never a stated fact.

**Make it deeper, not bigger.** Before handing over a prompt for real work, add the few things a professional would insist on that the user didn't say, and mark them as added:

- what the pro would start from: the real file, a recording, a reference, not a summary of it
- the choice that should be tried rather than argued about, such as two quick versions side by side
- one check that doesn't rely on the user's or the agent's opinion

Never widen the job. If an addition creates a second task, offer it separately.

## Long or dictated notes

Thinking out loud is not a list of orders. Sort it before translating:

- **Orders:** do these.
- **Maybes** ("maybe", "idk", "if you think it's a bad idea, don't"): give an honest verdict with a reason, then act on that verdict only when it's small and easy to undo.
- **Questions:** answer them.
- **Praise:** write down what must not change.

Number the results so nothing gets lost, and keep the user's words beside each.

## When they can't name it

If the description could mean two or three different problems, list each with its term and the one sign that tells it apart. Say which is likeliest and why. When they ask for better words, give up to five, ranked by how much each would change what gets built, each with what it lets them ask for.

## Feeling words

"Cooler", "epic" and "alive" are real feedback without a target. Find what on the screen or in the sound causes the feeling, and turn it into something a person could point at. Keep the feeling in the prompt as the goal. Offer the two likeliest causes if it isn't clear.

| Plain words | Look for |
|---|---|
| Make it cooler | Weak silhouette or pose, unclear power fantasy, no single focal point |
| Make it feel alive | Missing secondary motion, idle animation, ambient movement or reactive light |
| Too fast, no build-up | Pacing; no anticipation beat or hold before the payoff |
| Spoils it before I see it | Early tell; rarity leaking through colour, sound or timing |
| Should feel rewarding | Payoff feedback that scales with rarity: hold, light, sound, camera |
| So bright I can't see | Overexposure, too much bloom, low value contrast between subject and background |
| Janky, robotic, too many sounds | No limit on simultaneous sounds, no ducking, no pitch variation, uneven loudness |
| Too busy | Visual noise; competing focal points |
| Looks silly | Tone mismatch: one shape or prop fights the character's nature |
| Looks like slop | Default assets, no shared shape language or palette |
| Too far to walk | Dead travel time |

## Seed glossary: games

| Plain words | Term |
|---|---|
| Keeps sliding after I let go | Low friction or deceleration; momentum |
| Reacts late when I press | Input latency |
| Jump still works just after the ledge | Coyote time |
| Pressed early and it still counted | Input buffering |
| Freezes for a split second on a hit | Hit stop |
| Can't be hurt while rolling | Invincibility frames (i-frames) |
| Enemy winds up before attacking | Telegraph; anticipation frames |
| Walks through walls | Collision failure; tunneling if caused by high speed |
| Hit me but didn't touch me | Hitbox/hurtbox mismatch |
| Enemies chase when I get close | Aggro radius; detection range |
| Enemy gets stuck on corners | Pathfinding or navmesh issue |
| Things appear out of nowhere | Pop-in; draw distance or level of detail (LOD) |
| Surfaces flicker against each other | Z-fighting |
| Picture splits sideways | Screen tearing |
| Feet slide while walking | Foot sliding; animation and movement speed mismatch |
| Character snaps back online | Rubber-banding |
| Health and ammo on screen | HUD |
| Different map every time | Procedural generation |
| Makes hits feel good | Game feel; juice |
| I tapped beside the button and it still counted | Hit slop |
| Decides which move plays and when it may change | Animation state machine |
| One move melts into the next | Animation blending; crossfade |
| Losers get a secret boost to catch up | Rubber-banding (difficulty) |
| How fast I get better, and how far I can go | Skill curve; skill floor and ceiling |
| Game stutters even though the frame rate looks fine | Uneven frame timing; frame pacing |

## Seed glossary: game AI

Pick the simplest one that does the job: FSM first, then behavior tree or utility AI. GOAP only when plans must surprise.

| Plain words | Term |
|---|---|
| It's always in one mode: idle, chase, attack | Finite state machine (FSM) |
| It works down a list of if-this-then-that choices | Behavior tree (BT) |
| It scores every option and picks the best right now | Utility AI |
| It makes its own plan to reach a goal | Goal-oriented action planning (GOAP) |
| The map of where characters can walk | Navigation mesh (navmesh) |
| Moves smoothly around others instead of bumping | Steering behaviors |
| Looks for the best spot to stand, such as cover | Environment query system (EQS, Unreal's name); tactical position scoring |
| Enemies go for whoever annoys them most | Threat table; aggro |
| The game quietly gets harder or easier as I play | AI director; dynamic difficulty |

## Seed glossary: game design

| Plain words | Term |
|---|---|
| What you do over and over | Core loop |
| A choice with no obvious best answer | Meaningful choice |
| Two things that are better together | Synergy |
| One strategy beats all the others | Dominant strategy |
| Hard and easy moments taking turns | Pacing; interest curve |
| Challenge that matches my skill | Flow; difficulty curve |
| Where money comes in and goes out | Sources and sinks |
| Winning by paying | Pay-to-win |
| Nobody should die too fast or too slow | Time to kill |
| I can follow what's happening in the fight | Combat readability |

## Seed glossary: art and animation

| Plain words | Term |
|---|---|
| Know who it is from the outline alone | Silhouette |
| Round feels friendly, spiky feels dangerous | Shape language |
| Light against dark guides the eye | Value structure |
| The first thing I look at | Focal point |
| Surfaces react to light like real metal or skin | Physically based rendering (PBR) |
| Looks painted, not realistic | Stylized; hand-painted textures |
| Shadows painted into the gaps | Baked ambient occlusion |
| Glowing edge that lifts someone off the background | Rim light |
| The place tells a story without words | Environmental storytelling |
| Something huge I always steer by | Landmark; weenie (theme parks) |
| Rough shapes first, details later | Blockout; greybox |
| The wind-up before a move | Anticipation |
| The settle after a move | Follow-through |
| Hair and cloth arrive a moment later | Secondary motion; overlapping action |

## Seed glossary: music and sound

| Plain words | Term |
|---|---|
| Music changes with what happens | Adaptive music |
| Instruments join as it gets tense | Vertical layering |
| Music jumps to another part on the beat | Horizontal re-sequencing |
| A short tune that means one person or place | Leitmotif |
| Everything gets quieter for something important | Ducking |
| A short sound that says I won | Stinger |
| The background hum of a place | Ambience; room tone |

## Seed glossary: software

| Plain words | Term |
|---|---|
| The part people see | Front end; UI |
| The part behind the scenes | Back end; server side |
| Two apps talking to each other | API integration |
| App gets told when something happens | Webhook; event |
| Proving who you are | Authentication |
| What you're allowed to do | Authorization; permissions |
| Page jumps around while loading | Layout shift |
| Works on phone and computer | Responsive design |
| Grey boxes while loading | Skeleton screen |
| Loads more as I scroll | Infinite scroll; pagination |
| Saves a copy so it's faster | Caching |
| Too many requests, got blocked | Rate limiting |
| Used to work, now broken | Regression |
| Only breaks sometimes | Intermittent bug; possible race condition |
| Clean up code, same behavior | Refactoring |
| Changing the database's shape | Schema migration |
| Adding one more takes minutes, no new code | Data-driven design |
| Doing it twice only counts once | Idempotency |
| Two things happen at once and it breaks | Race condition |
| The server decides, not the player's device | Server-authoritative |
| Somebody copied an item | Duplication exploit (dupe) |
| How much a phone can handle | Performance budget |
| Loads only when needed | Lazy loading; streaming |
| Change one part without breaking the others | Decoupled; loose coupling |
| Same start always gives the same result | Deterministic; seeded randomness |
| Reuse things instead of making new ones each time | Object pooling |

## Medical reports

Translate reported symptoms into clinical wording for a qualified clinician to review. Accuracy comes before sounding clinical.

- Translate the symptom, never infer a diagnosis. "Ear hurts" is otalgia, not otitis media.
- Keep similar symptoms apart. Ear pain is otalgia; ringing is tinnitus.
- Never invent laterality, onset, duration, severity, frequency, or history. Mark each missing detail the report needs as [not specified].
- Attribute what the patient said: "Patient reports...". Keep it separate from exam findings and test results.
- Preserve negatives and uncertainty exactly.
- If the wording is ambiguous ("dizzy" may be vertigo, lightheadedness, or imbalance), keep the patient's words and flag it for clarification.
- Avoid abbreviations that could be misread.
- Do not include patient identifiers in agent prompts or examples.

| Plain words | Term |
|---|---|
| Ear hurts | Otalgia |
| Ringing in the ear | Tinnitus |
| Ear feels full or plugged | Aural fullness |
| Fluid coming out of the ear | Otorrhea |
| Everyday sounds are too loud | Reduced sound tolerance; possible hyperacusis |
| Room is spinning | Vertigo |
| Short of breath | Dyspnea |
| Heart racing or fluttering | Palpitations |
| Trouble swallowing | Dysphagia |
| Pins and needles | Paresthesia |
| Joint pain | Arthralgia |
| Muscle pain | Myalgia |
| Itching | Pruritus |
| Throwing up | Emesis |
| Light hurts my eyes | Photophobia |
| Seeing double | Diplopia |

Example:

Input: "Their ear hurts."
Output: "Patient reports otalgia. Laterality: [not specified]. Onset and duration: [not specified]."

Input: "Left ear's been ringing for a month."
Output: "Patient reports left-sided tinnitus of one month's duration."

## Adding a field

Collect a few real phrases the user hears or says (with identifiers removed), the preferred term for each, commonly confused pairs, details a report must include, and any house style. Add a glossary table plus rules for what must never be assumed.