---
title: Lightning, not vines
topic: effects
level: some practice
summary: Hard corners, a thin core and a new path ten times a second.
---
# 3. Lightning, not vines

![A bolt that strikes](../effects/lightning/right.gif)

> **Flashing pictures.** This effect flickers. In a game keep flashes of the whole screen to three in a second at most, and give players a switch to turn them off.

## The mistake

![A thick glowing line that sways](../effects/lightning/mistake.gif)

Our lightning looked like glowing vines, three times in a row. We made it brighter, then thinner, then gave it more branches. It was still a vine, because we had never asked what makes the eye see a plant:

- smooth bends
- the same thickness everywhere, and it's thick
- it stays, and it sways

## The fix

We watched slow-motion films of real lightning and wrote down what happens. Then the list was easy:

1. **Hard corners.** Straight pieces with sharp kinks between them, and no two pieces equally long. Large bends first, then smaller kinks on them, then tiny ones on those. That is `Way` in [effect.hlsl](../effects/lightning/effect.hlsl).
2. **A very thin white core.** The colour is only in the light around it.
3. **It searches first.** A faint feeler comes down, and only its tip glows.
4. **Then it's there at once.** It doesn't grow.
5. **It strikes again and again,** ten times in a second, each time on another path. Whatever stands still for longer than a tenth of a second starts to look grown.
6. **Side branches end in nothing.** They leave at a sharp angle and get thinner.
7. **It falls to pieces.** It doesn't fade as one long line.

## Try it

Open the viewer and choose **Lightning**.

1. Set the speed to 0.1× and find the feeler, the strike and the falling to pieces.
2. Set **Branches** to 0. You'll see how much of the lightning is in the main line alone.
3. Press **Show the mistake** and pause it. Now find the three signs of a plant.

## Remember

When three repairs in a row don't help, the plan is wrong and not the numbers. Go and look at the real thing.
