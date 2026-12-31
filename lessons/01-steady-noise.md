---
title: Noise that does not fall into tiles
topic: effects
level: first steps
summary: Make soft random clouds that look the same on every graphics card.
---
# 1. Noise that does not fall into tiles

![Soft clouds](../effects/steady-noise/right.gif)

**What it is for.** Dust, mist, fire, cracks and dry brush strokes all begin with noise: random numbers, softly blended. If you understand this one, you can read most effect shaders.

## How it works

Lay a grid over the picture. Each corner gets a random number, and every point in between is a mix of the four corners around it. That gives blurry lumps. Add a second layer with lumps half as large and half as strong, then a third, and you have clouds.

## The mistake

![Clouds broken into square tiles](../effects/steady-noise/mistake.gif)

Most tutorials get their random number like this:

```hlsl
frac(sin(dot(cell, float2(127.1, 311.7))) * 43758.5453)
```

It looked perfect in our preview. In Unreal our mist fell apart into squares.

Two neighbouring cells share a corner, so both have to work out the same number for it. One gets there as "my cell plus one", the other as "my cell". The compiler may calculate these in two different ways, and the last digit differs. Then the line above multiplies that tiny difference by 43758, and the two cells no longer agree at all.

The picture above is rebuilt: the shader adds the difference on purpose, so that you see it on any computer.

## The fix

Use whole numbers. They have no last digit to disagree about. That is the function `Dice` in [effect.hlsl](../effects/steady-noise/effect.hlsl). It multiplies and shifts whole numbers until nothing of the pattern is left.

## Try it

Open the viewer and choose **Steady noise**.

1. Set **Layers** to 1, then push it up one by one. Watch what each layer adds.
2. Set **Scale** to 2, then 20. The same shader is now a storm cloud, then sand.
3. Press **Show the mistake** and look for the edges of the squares.

## Remember

A preview on one computer proves little. Look at the effect in the engine before you build ten more on top of it.
