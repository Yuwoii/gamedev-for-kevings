# Put an effect into Unreal

These shaders go through a real HLSL compiler each time we change them, but we have not yet clicked through these steps in the editor with every one of them. If a step is wrong, please open an issue.

## An effect that lies in the world (the lightning)

1. In the Content Browser: right click, **Material**, and open it.
2. In the details of the material set **Blend Mode** to *AlphaComposite (Premultiplied Alpha)* and **Shading Model** to *Unlit*. Tick **Two Sided**.
3. Right click in the graph and add a node called **Custom**. Set its **Output Type** to *CMOT Float 4*.
4. Paste the text of `unreal.txt` into **Code**.
5. Under **Inputs** add these names, exactly as written: `UV`, `Size`, `Time`, and then every name in `params` of `effect.json`, in any order.
6. Connect them:

   | Input | Node |
   |---|---|
   | `UV` | TextureCoordinate |
   | `Size` | Constant2Vector: width and height of your plane, for example 1600 and 900 |
   | `Time` | Time |
   | all others | a ScalarParameter each, with the default from `effect.json` |

7. Put a **ComponentMask** with R, G and B behind the Custom node and connect it to **Emissive Color**. A second one with only A goes to **Opacity**.
8. Lay the material on a plane that stands upright.

## An effect that bends the picture (the ripple)

As above, with these differences:

- Set **Material Domain** to *Post Process*.
- Add a **SceneTexture** node, set to *PostProcessInput0*, and one more input on the Custom node, called `Tex`. Connect the two. The shader does not use `Tex` by name, but without this wire Unreal leaves out the function that reads the picture.
- `UV` comes from the **ScreenPosition** node (ViewportUV), and `Size` from **ViewSize**.
- Only **Emissive Color** is connected.
- Put a **Post Process Volume** into the level, tick **Infinite Extent**, and add the material under **Post Process Materials**.

## Start it at the right moment

In the viewer an effect plays again and again. In a game it should start when something hits. Replace the **Time** node with a ScalarParameter called `Age` and count it up in your Blueprint, beginning at 0 when the blow lands.

## It is far too bright

Unreal's camera opens up in dark places, and everything that glows by itself grows brighter with it. Multiply the light by `min(1, 1.8 / exposure)`, where `exposure` comes from the **EyeAdaptation** node. In our game that ended the white blobs in the shade.
