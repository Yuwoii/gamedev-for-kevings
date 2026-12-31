---
title: Rocks, not potatoes
topic: blender
level: first steps
summary: Make rocks in Blender with a short Python script.
---
# 4. Rocks, not potatoes

![Three broken rocks](../blender/rocks/rocks.png)

**What it is for.** Any landscape. You also learn how a script can build models in Blender, so that a hundred rocks are as much work as one.

## The mistake

![Three lumpy potatoes](../blender/rocks/potatoes.png)

The first idea everybody has: take a ball and push it in and out with noise. That gives a potato. More noise gives a lumpier potato.

We had a second problem in our valley. A few good rocks, turned and scaled, stood everywhere, and people noticed that they were the same ones. The eye remembers outlines.

## The fix

Stone breaks along flat faces. So **cut first, and add bumps later**:

1. **Outline.** Start with a ball and cut pieces off it with flat planes. About twenty large cuts, then many shallow ones that chip the corners.
2. **Middle.** Large, weak lumps, so that no face is quite flat. Some rocks also get layers.
3. **Grain.** Tiny bumps, just strong enough to catch the light.

For more variety change the **outline** and not the size: another seed, another number of cuts, flat or tall.

## Try it

The script is [blender/rocks/rocks.py](../blender/rocks/rocks.py). Choose one way:

- **With Blender installed:** open the tab **Scripting**, load the file, press **Run**. Save your own work first, because the script empties the scene. `rocks.glb` and `rocks.png` appear next to the script.
- **Without opening Blender,** with Python 3.13: `pip install bpy`, then `python rocks.py`.

Then change something in `ROCKS` at the top:

1. Set `cuts` to 4, then to 60.
2. Give all three the same `size` but another `seed`. Can you still tell them apart?
3. Run `python rocks.py potato` to see the mistake.

## Remember

Look at a new model in plain grey, with a low sun from the side, before you give it a texture. Nice textures hide bad shapes until it's too late.
