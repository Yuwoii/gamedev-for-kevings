---
title: A heavy blow bends the air
topic: effects
level: first steps
summary: Give a hit weight by moving the picture instead of adding light.
---
# 2. A heavy blow bends the air

![A ring that bends the picture](../effects/air-ripple/right.gif)

**What it is for.** The strongest hits in your game. The ring paints nothing. It pushes the picture behind it a little to the side, as hot air does over a road.

## How it works

For every point of the screen the shader asks: how far am I from the middle of the blow, and where is the ring now? Close to the ring it reads the picture from a slightly different place. The push goes out, back and out again, weaker each time, like rings on water.

## The mistake

![A round ring with rainbow edges](../effects/air-ripple/mistake.gif)

When our hits felt weak, we made them brighter. They got brighter and still felt weak. What was missing was an answer from the world: air, dust, the ground.

The ring has its own trap. A perfect circle with strong rainbow colours looks like a soap bubble.

## The fix

- The ring is **not quite round**. It wobbles by about one hundredth of its size. You don't notice it, but without it the ring looks drawn.
- It is **gone after half a second** or less.
- Red and blue come apart **only a little** at the crest. For us everything above 0.16 was a rainbow.
- **Only heavy hits get one.** When every punch bends the air, none of them is special.

## Try it

Open the viewer and choose **Ripple in the air**. Look at the bamboo and the ridges, not at the ring.

1. Set the speed to 0.1× and watch one stem while the ring passes.
2. Turn **Split** up slowly. Stop when it starts to look like a bubble.
3. Turn **Strength** down until you nearly miss it. The best value is a bit above that.

## Remember

Ask what the blow does to the air, the ground and the person who was hit. Add light last.
