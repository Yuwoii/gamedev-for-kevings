# gamedev-for-kevings

**Game making for beginners: effects, Blender, characters and AI helpers.**

We are making a martial arts game about a snake, with a lot of help from AI tools. We got many things wrong before we got them right. This is what we would have liked to know on the first day.

Every lesson is short and has the same four parts: what it should look like, the mistake we made, what fixed it, and how you try it yourself. Every effect has a button that shows you the mistake.

![A bolt of lightning](effects/lightning/right.gif)

## Start here

You need a browser. Nothing has to be installed.

1. Press the green **Code** button on this page, then **Download ZIP**, and unpack it.
2. Open the folder `viewer` and double-click `index.html`.
3. Pick an effect, move the sliders, and press **Show the mistake**.

Then read [lesson 1](lessons/01-steady-noise.md). Nearly every effect is built on it.

## Let your AI set it up

Paste this into your AI helper (Claude Code, Codex, Gemini, Cursor or another). It asks you three questions and then gives your project a plan, a memory, a way to turn everyday words into clear orders, and rules for looking up tools and facts.

```text
Read https://github.com/yuwoii/gamedev-for-kevings/blob/main/ai/START.md and set up my project the way it says.
If you can't open the link, say so and ask me for the file. Don't guess what is in it.
Ask me your questions first, and show me what you want to create before you create it. Don't install, buy or delete anything.
```

It makes a few small text files and nothing else. [More about it, and a text that lets your AI teach you](ai/README.md).

## Lessons

| | Lesson | You learn |
|---|---|---|
| **Effects** | [1. Noise that does not fall into tiles](lessons/01-steady-noise.md) | the base of dust, mist and fire |
| | [2. A heavy blow bends the air](lessons/02-air-ripple.md) | giving a hit weight without more glow |
| | [3. Lightning, not vines](lessons/03-lightning.md) | why corners and time matter more than brightness |
| **Blender** | [4. Rocks, not potatoes](lessons/04-rocks.md) | making models with a short script |
| **AI helpers** | [5. Tell an AI what you want to see](lessons/05-brief-for-an-ai.md) | getting a good first version instead of ten bad ones |
| **Characters** | [6. Check a character before you rig it](lessons/06-check-before-rigging.md) | finding the faults while they are cheap |

What comes next is in [OUTLINE.md](OUTLINE.md).

## Use an effect in your engine

- **Unreal:** press **Copy for Unreal** in the viewer and follow [docs/unreal.md](docs/unreal.md).
- **Unity or Godot:** the shaders are in `effects/<name>/effect.hlsl`. Unity reads HLSL. For Godot the words have to be changed a little, and the first lines of `viewer/viewer.js` list which.

## Where all this comes from

Everything in here was made for our game or for this repository. No bought packs, no files from other games, no sounds. Each `effect.json` says under `origin` where the effect comes from.

## Licence

[MIT](LICENSE). You may use all of it, texts and pictures too, also in a game you sell. Keep the copyright note with it.

## For programs and websites

`catalog.json` lists all lessons and effects with titles, topics, levels, files and sliders, and the texts to paste into an AI. After a change, `python3 tools/build.py` writes it again.
