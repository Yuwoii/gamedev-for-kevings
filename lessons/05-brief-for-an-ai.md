---
title: Tell an AI what you want to see
topic: ai helpers
level: first steps
summary: Get a good first version by describing a picture and its seconds.
---
# 5. Tell an AI what you want to see

AI helpers write our shaders, scripts and code. How good the first version is depends mostly on what we ask for.

## The mistake

> Make an epic lightning spell with lots of energy.

"Epic" can't be built, and "energy" is no thing. The helper has to guess, and it guesses what it has seen most often: a glowing ball with rings around it. Then you say "more epic", and you get more rings.

One of our spells went through many half-finished previews like that. The version that was accepted at once came from a different order: references first, then a list with seconds, and only then code.

## The fix

**1. One word for the thing.** A mountain, a flood, a bell. If you can't name it, nobody will recognise it.

**2. What does it do to people and to the ground?** Pressed flat, swept away, thrown apart. This is the part that beginners forget most often, and no glow makes up for it.

**3. One reference for each question.** A folder of pretty pictures doesn't help. These four questions do:

| Question | Look at |
|---|---|
| How is it built, how does it move? | nature, films of the real thing |
| When does it hit, how long does it stay? | games |
| How does its edge look, how does it break up? | hand-drawn animation |
| How does it sound? | a recording of the real thing |

Take the pattern from them, never the picture itself.

**4. A list with seconds.** Every moment gets a time and **one** thing to look at. "At 0.45 s the wave is 0.9 m high" is something a helper can build and you can check.

**5. Say what you don't want.** We keep a list of everything that was turned down, in the words that were used. The helper reads it before it starts. That list saves us more time than any other page.

Better:

> Lightning that strikes the ground 3 m in front of the player. 0 to 0.5 s: a faint feeler looks for its way down, only its tip glows. 0.55 s: the bolt is there at once. Until 1.2 s: it strikes ten times a second, each time on another path. Then it falls to pieces. Hard corners, a white core as thin as a finger. No smooth bends, nothing that sways, no ball of light. First show me one still at 0.55 s.

## Try it

Copy [templates/effect-brief.md](../templates/effect-brief.md) and fill it in for one effect. It takes ten minutes. If you get stuck on a line, that is the line the helper would have guessed.

## When you get the first version

- Look at **one still** of the hit first. Would a stranger know what it is?
- Lay it beside your reference and write down the **three largest differences**, as "theirs is ..., ours is ...". Ask for the largest one first.
- After **three rounds** without getting closer, stop changing numbers. The idea or the way of building it is wrong.
- A helper can check that the code runs. Whether it looks good is your decision.
