"""Puts everything together: python3 tools/build.py. Run it after each change of an effect or a lesson.

It writes catalog.json (the list of all lessons and effects, for websites and programs), viewer/data.js (the same with the shaders in it, for the viewer)
effects/<name>/unreal.txt (the shader, ready to paste into a Custom node)
and ai/ONE-FILE.md (ai/START.md with all its templates and ai/SOURCES.md, for an AI that can't open links). It stops if something does not fit together.
With --compile each Unreal text also goes through a real HLSL compiler (pip install slangpy)."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
KINDS = {'picture', 'post-process', 'translucent'}
LEVELS = {'first steps', 'some practice'}


def front(path):
    """The lines between the two --- at the top of a lesson, as `name: value`."""
    parts = path.read_text(encoding='utf-8').split('---\n', 2)
    assert len(parts) == 3 and not parts[0], f'{path}: it has to begin with ---'
    out = dict(line.split(': ', 1) for line in parts[1].strip().splitlines())
    for name in ('title', 'topic', 'level', 'summary'):
        assert out.get(name), f'{path}: no {name}'
    assert out['level'] in LEVELS, f'{path}: level {out["level"]}'
    return out


def unreal(e, code):
    # The inside of a Custom node is the inside of a function, and a function cannot hold others. A struct can.
    picture = '#define Picture(q) SceneTextureLookup(ClampSceneTextureUV(ViewportUVToSceneTextureUV(q, 14), 14), 14, false).rgb\n' if e['kind'] == 'post-process' else ''
    names = ', '.join(p['name'] for p in e['params'])
    return f'{picture}struct FEffect\n{{\n{code.strip()}\n}};\nFEffect Own;\nreturn Own.Effect(UV, Size, Time, {names});\n'


def main():
    effects, full = [], []
    for path in sorted(ROOT.glob('effects/*/effect.json')):
        e = json.loads(path.read_text(encoding='utf-8'))
        folder = path.parent
        assert e['id'] == folder.name and e['kind'] in KINDS and e['origin'], path
        assert (ROOT / e['lesson']).exists(), f'{path}: no lesson {e["lesson"]}'
        code = (folder / 'effect.hlsl').read_text(encoding='utf-8')
        takes = re.search(r'float4 Effect\(float2 uv, float2 size, float time, ([^)]*)\)', code)
        assert takes, f'{folder}: no function Effect'
        assert [t.split()[-1] for t in takes[1].split(',')] == [p['name'] for p in e['params']], f'{folder}: effect.json and Effect() name different numbers'
        for p in e['params']:
            assert p['min'] <= p['default'] <= p['max'] and p['does'], f'{folder}: {p["name"]}'
        text = unreal(e, code)
        (folder / 'unreal.txt').write_text(text, encoding='utf-8')
        e['files'] = {k: f'effects/{e["id"]}/{f}' for k, f in (('shader', 'effect.hlsl'), ('unreal', 'unreal.txt'), ('right', 'right.gif'), ('mistake', 'mistake.gif'))}
        effects.append(e)
        full.append({**e, 'code': code, 'unreal': text})
    lessons = []
    for path in sorted(ROOT.glob('lessons/*.md')):
        name = f'lessons/{path.name}'
        lessons.append({'id': path.stem[3:], 'order': int(path.name[:2]), **front(path), 'file': name, 'effects': [e['id'] for e in effects if e['lesson'] == name]})
        for link in re.findall(r'\]\((?!https?:|#)([^)#]+)', path.read_text(encoding='utf-8')):
            assert (path.parent / link).exists(), f'{path}: dead link {link}'
    paste = [{'title': t, 'text': x.strip()} for t, x in re.findall(r'## \d+\. (.+?)\n.*?```text\n(.*?)```', (ROOT / 'ai/README.md').read_text(encoding='utf-8'), re.S)]
    assert len(paste) == 2 and paste[0]['text'] in (ROOT / 'README.md').read_text(encoding='utf-8'), 'README.md and ai/README.md hold different texts to paste'
    start = (ROOT / 'ai/START.md').read_text(encoding='utf-8')
    names = re.findall(r'`(ai/files/[^`]+)`', start)
    assert sorted(names) == sorted(str(p.relative_to(ROOT).as_posix()) for p in ROOT.glob('ai/files/**/*.md')), 'ai/START.md does not name every file in ai/files'
    blocks = ''.join(f'\n## The file {n}\n\n````text\n{(ROOT / n).read_text(encoding="utf-8").strip()}\n````\n' for n in names)
    (ROOT / 'ai/ONE-FILE.md').write_text(f'<!-- Written by tools/build.py from ai/START.md and ai/files. Change those instead. -->\n{start.strip()}\n\n# The files\n\nYou have them all here. Nothing has to be opened.\n{blocks}\n{(ROOT / "ai/SOURCES.md").read_text(encoding="utf-8").strip()}\n', encoding='utf-8')
    order = {l['file']: l['order'] for l in lessons}
    effects.sort(key=lambda e: order[e['lesson']])
    full.sort(key=lambda e: order[e['lesson']])
    (ROOT / 'catalog.json').write_text(json.dumps({'version': 1, 'paste_into_ai': paste, 'lessons': lessons, 'effects': effects}, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    (ROOT / 'viewer' / 'data.js').write_text('// Written by tools/build.py. Change the files in effects/ instead.\nwindow.CATALOG = ' + json.dumps({'effects': full}, ensure_ascii=False) + '\n', encoding='utf-8')
    print(len(lessons), 'lessons and', len(effects), 'effects')
    if '--compile' in sys.argv:
        compiles(full)


def compiles(full):
    import slangpy
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        device = slangpy.Device(type=slangpy.DeviceType.cpu, compiler_options={'include_paths': [pathlib.Path(folder)]})
        for e in full:
            head = 'Texture2D Scene; SamplerState Smooth;\nfloat2 ViewportUVToSceneTextureUV(float2 q, uint i) { return q; }\nfloat2 ClampSceneTextureUV(float2 q, uint i) { return q; }\nfloat4 SceneTextureLookup(float2 q, int i, bool b) { return Scene.SampleLevel(Smooth, q, 0); }\n'
            takes = ', '.join(f'float {p["name"]}' for p in e['params'])
            gives = ', '.join(str(float(p['default'])) for p in e['params'])
            name = e['id'].replace('-', '_')
            (pathlib.Path(folder) / f'{name}.slang').write_text(f'{head}float4 Node(float2 UV, float2 Size, float Time, {takes})\n{{\n{e["unreal"]}}}\nRWStructuredBuffer<float4> Out;\n[shader("compute")][numthreads(1, 1, 1)] void main(uint3 i : SV_DispatchThreadID) {{ Out[0] = Node(float2(0.5, 0.5), float2(1280, 720), 0.5, {gives}); }}\n')
            device.load_module(f'{name}.slang')
            print('compiles:', e['id'])


main()
