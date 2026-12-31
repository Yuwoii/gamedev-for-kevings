# gamedev-for-kevings

**Give this to your AI, and it finds the best free help for the game you want to make.**

There are already very good free repositories for nearly everything in game making. The hard part is finding the right one, checking it, and keeping your work in order. The text below teaches your AI to do that.

We are making a martial arts game about a snake, with a lot of help from AI tools. This is how we work, with a few lessons from our own mistakes.

## Let your AI set it up

Paste this into your AI helper (Claude Code, Codex, Gemini, Cursor or another). It asks you three questions, searches for the best free repositories and tools for your project, checks licence, age and safety, and tells you which one it would take. Then it gives your project one plan, one memory and a way to turn everyday words into clear orders.

```text
Read https://github.com/yuwoii/gamedev-for-kevings/blob/main/ai/START.md and set up my project the way it says.
If you can't open the link, say so and ask me for the file. Don't guess what is in it.
Ask me your questions first, and show me what you want to create before you create it. Don't install, buy or delete anything.
```

It makes a few small text files and nothing else. [More about it, and a text that lets your AI teach you](ai/README.md). If you'd rather look yourself: [free sources we looked at](ai/SOURCES.md).

![A bolt of lightning](effects/lightning/right.gif)

## Try our effects

You need a browser. Nothing has to be installed.

1. Press the green **Code** button on this page, then **Download ZIP**, and unpack it.
2. Open the folder `viewer` and double-click `index.html`.
3. Pick an effect, move the sliders, and press **Show the mistake**.

Then read [lesson 1](lessons/01-steady-noise.md). Nearly every effect is built on it.

## A few lessons of our own

Each has the same four parts: what it should look like, the mistake we made, what fixed it, and how you try it yourself.

| | Lesson | You learn |
|---|---|---|
| **Effects** | [1. Noise that does not fall into tiles](lessons/01-steady-noise.md) | the base of dust, mist and fire |
| | [2. A heavy blow bends the air](lessons/02-air-ripple.md) | giving a hit weight without more glow |
| | [3. Lightning, not vines](lessons/03-lightning.md) | why corners and time matter more than brightness |
| **Blender** | [4. Rocks, not potatoes](lessons/04-rocks.md) | making models with a short script |
| **AI helpers** | [5. Tell an AI what you want to see](lessons/05-brief-for-an-ai.md) | getting a good first version instead of ten bad ones |
| **Characters** | [6. Check a character before you rig it](lessons/06-check-before-rigging.md) | finding the faults while they are cheap |

## Use an effect in your engine

- **Unreal:** press **Copy for Unreal** in the viewer and follow [docs/unreal.md](docs/unreal.md).
- **Unity or Godot:** the shaders are in `effects/<name>/effect.hlsl`. Unity reads HLSL. For Godot the words have to be changed a little, and the first lines of `viewer/viewer.js` list which.

## Where all this comes from

Everything in here was made for our game or for this repository. No bought packs, no files from other games, no sounds. Each `effect.json` says under `origin` where the effect comes from.

## Licence

[MIT](LICENSE). You may use all of it, texts and pictures too, also in a game you sell. Keep the copyright note with it.

## For programs and websites

`catalog.json` lists all lessons and effects with titles, topics, levels, files and sliders, and the texts to paste into an AI. After a change, `python3 tools/build.py` writes it again.
