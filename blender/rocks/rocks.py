"""Makes rocks that look broken and not like potatoes.

Without opening Blender (Python 3.13 and `pip install bpy`):   python rocks.py
With Blender installed:                                        blender --background --python rocks.py
Or open the Scripting tab in Blender, load this file and press Run.

It writes rocks.glb next to this file, which Unreal, Unity and Godot can import, and rocks.png, a picture of them.
Change the numbers in ROCKS and run it again."""
import math
import pathlib
import sys

import bpy
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent if '__file__' in globals() else pathlib.Path.home()

# One line for each rock.
# seed:   another number, another rock
# size:   half its width, depth and height in metres
# cuts:   how many flat faces are broken off. 0 leaves a potato
# layers: how far its layers stand out, in metres. 0 for none
ROCKS = [
    dict(seed=3, size=(1.0, .8, .7), cuts=22, layers=0),
    dict(seed=8, size=(1.3, .9, .5), cuts=16, layers=.06),
    dict(seed=21, size=(.6, .55, 1.2), cuts=26, layers=0),
]
FINE = 220      # points from top to bottom. More is finer and slower


def noise(p, seed):
    """Soft lumps, -1 to 1, for a list of places."""
    i = np.floor(p).astype(np.int64)
    f = p - i
    f = f * f * (3 - 2 * f)
    out = 0
    for corner in np.ndindex(2, 2, 2):
        c = i + corner
        k = (c[..., 0] * 1597334677 ^ c[..., 1] * 3812015801 ^ c[..., 2] * 2798796415 ^ seed * 1183186591) & 0xffffffff
        k = ((k ^ k >> 15) * 2246822519) & 0xffffffff
        k = ((k ^ k >> 13) * 3266489917) & 0xffffffff
        out = out + np.prod(np.where(corner, f, 1 - f), -1) * ((k ^ k >> 16) / 0xffffffff)
    return out * 2 - 1


def layers_of_noise(p, seed, many=5):
    return sum(noise(p * 2.0 ** k, seed + k) * .5 ** (k + 1) for k in range(many))


def rock(seed, size, cuts, layers):
    """Every point of a ball is moved along its own direction. Gives back the points and the faces."""
    dice = np.random.default_rng(seed)
    down, round_ = np.meshgrid(np.linspace(0, math.pi, FINE), np.linspace(0, 2 * math.pi, 2 * FINE, endpoint=False), indexing='ij')
    way = np.stack([np.sin(down) * np.cos(round_), np.sin(down) * np.sin(round_), np.cos(down)], -1)

    # Step 1, the outline: planes cut pieces off the ball. This makes a rock. Bumps alone make a potato.
    far = np.ones(down.shape)
    # A few large cuts first. Then many shallow ones, which only reach the corners and chip them.
    for k in range(cuts * 5):
        plane = dice.normal(size=3)
        plane /= np.linalg.norm(plane)
        faces, deep = way @ plane, dice.uniform(.5, .92) if k < cuts else dice.uniform(.72, .98)
        far = np.minimum(far, np.where(faces > .05, deep / np.maximum(faces, .05), 9))
    p = way * far[..., None] * np.array(size)

    # Step 2, the middle: large lumps, so that no face is quite flat.
    out = (.10 if cuts else .30) * layers_of_noise(p * 1.5, seed)
    if layers:
        height = (p[..., 2] + .16 * p[..., 0]) / .16 + .5 * noise(p, seed + 50)
        shelf = np.floor(height)
        out += layers * noise(np.stack([shelf * 3.7, shelf * 0 + .4, shelf * 0 + .7], -1), seed + 60) * np.sin(down)

    # Step 3, the grain: small, and only so strong that it catches light.
    out += .012 * layers_of_noise(p * 9, seed + 70, 3)
    p = p + way * out[..., None]
    p[..., 2] = np.maximum(p[..., 2], -size[2] * .55)          # it lies on the ground and does not balance on a point

    n, m = down.shape
    a = np.arange(n * m).reshape(n, m)
    b = np.roll(a, -1, 1)
    return p.reshape(-1, 3), np.stack([a[:-1], a[1:], b[1:], b[:-1]], -1).reshape(-1, 4)


def material():
    m = bpy.data.materials.new('rock')
    m.use_nodes = True
    s = m.node_tree.nodes['Principled BSDF']
    s.inputs['Base Color'].default_value = (.33, .31, .28, 1)
    s.inputs['Roughness'].default_value = .9
    return m


def build(rocks):
    grey, x = material(), 0
    for k, one in enumerate(rocks):
        points, faces = rock(**one)
        mesh = bpy.data.meshes.new(f'rock_{k + 1}')
        mesh.from_pydata(points.tolist(), [], faces.tolist())
        mesh.validate()
        # Flat edges stay hard, soft ones become smooth.
        mesh.shade_smooth()
        mesh.set_sharp_from_angle(angle=math.radians(32))
        mesh.materials.append(grey)
        o = bpy.data.objects.new(mesh.name, mesh)
        o.location = (x + one['size'][0], 0, one['size'][2] * .55)
        x += 2 * one['size'][0] + .35
        bpy.context.collection.objects.link(o)
    return x - .35


def picture(wide, where):
    """Low sun from the side: it shows the shape. Light from the front hides it."""
    bpy.ops.mesh.primitive_plane_add(size=60)
    ground = bpy.context.object
    earth = material()
    earth.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.20, .16, .11, 1)
    ground.data.materials.append(earth)
    bpy.ops.object.light_add(type='SUN', rotation=(math.radians(58), 0, math.radians(-52)))
    bpy.context.object.data.energy, bpy.context.object.data.angle = 4, .02
    bpy.ops.object.camera_add(location=(wide / 2, -wide * 1.6, 1.9), rotation=(math.radians(82), 0, 0))
    scene = bpy.context.scene
    scene.camera = bpy.context.object
    scene.camera.data.lens = 46
    world = bpy.data.worlds.new('sky')
    world.use_nodes = True
    world.node_tree.nodes['Background'].inputs['Color'].default_value = (.42, .55, .72, 1)
    world.node_tree.nodes['Background'].inputs['Strength'].default_value = .45
    scene.world = world
    scene.render.engine = 'CYCLES'
    scene.cycles.samples, scene.cycles.use_denoising = 32, True
    scene.render.resolution_x, scene.render.resolution_y = 1200, 480
    scene.render.filepath = str(where)
    bpy.ops.render.render(write_still=True)


def main():
    # `potato` as the last word shows the mistake: the same rocks without cuts.
    potato = sys.argv[-1] == 'potato'
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    wide = build([{**r, 'cuts': 0, 'layers': 0} for r in ROCKS] if potato else ROCKS)
    if not potato:
        bpy.ops.export_scene.gltf(filepath=str(HERE / 'rocks.glb'))
    picture(wide, HERE / ('potatoes.png' if potato else 'rocks.png'))


main()
