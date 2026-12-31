---
title: Check a character before you rig it
topic: characters
level: first steps
summary: Ten minutes of looking that saved us days of repairs.
---
# 6. Check a character before you rig it

A rig is the skeleton inside a character. Once it is in, every fault of the body moves along with it, and repairing the body often means rigging again.

## The mistake

We made a bandit from pictures with an AI model, rigged him and gave him animations. Only then did somebody see that a finger was missing. AI models that make bodies do such things all the time. We have had hair on a bald neck, and a wolf with a fifth leg.

## The fix: look first

Turn the character once around in plain grey, then tick these off.

**The body**
- [ ] Count the fingers. Both hands, front and back.
- [ ] Look from behind, from above and between the legs. The AI never saw a picture of those places and made them up.
- [ ] Nothing grows together that has to move: arms and body, legs and skirt, chin and collar.
- [ ] Hair and beard are closed shapes. Loose strands turn into crumbs in 3D.

**The pose**
- [ ] Arms about 45 degrees away from the body, fingers spread, no weapon in the hand.
- [ ] Both feet flat on the ground.

**The mesh**
- [ ] Doubled points are merged. In Blender: Edit Mode, select all, **Mesh > Merge > By Distance**.
- [ ] No side is inside out. In Blender turn on **Face Orientation** in the overlays: everything outside must be blue. Blender's pictures show both sides of a face, most games only the outer one, so you see such a hole for the first time in the game.

**The bumps**
- [ ] If scratches look like ridges and dents look like bumps, the green channel of the normal map is the wrong way up. Unreal wants it one way, Blender the other. Unreal has a tick box for it in the texture, **Flip Green Channel**.

## And after rigging

- Look at the marks for shoulders, hips and neck **from the side** too. A tool put ours up to 12 cm too low, and it looked fine from the front.
- Try six poses: both arms up, arms crossed, a deep squat, a wide step, a twist, a fist seen up close.
- Look at what a character carries while it **runs**. In a standing pose everything fits.
- If a pose looks broken, stop. Moving marks around until one pose looks right breaks the others.
- Before you blame your rig, play the same clip on the figure it was made for. Sometimes the clip itself bends the arm like that.

## Try it

Take any free character, turn on Face Orientation, and go through the list. Most free models fail at least one point.
