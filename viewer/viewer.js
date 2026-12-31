// Runs the effects of this repository in a browser. No install, no server: open index.html with a double click.
// The effects are written in HLSL, the shader language of Unreal and Unity. The few lines of HEAD let a browser read the same text.
const HEAD = `#version 300 es
precision highp float; precision highp int;
#define float2 vec2
#define float3 vec3
#define float4 vec4
#define lerp mix
#define frac fract
#define fmod mod
#define atan2 atan
#define saturate(x) clamp(x, 0.0, 1.0)
in vec2 uv; out vec4 result;
uniform sampler2D scene;
vec3 Picture(vec2 at) { return texture(scene, vec2(at.x, 1.0 - at.y)).rgb; }
`
const CORNERS = `#version 300 es
out vec2 uv;
void main() { vec2 q = vec2(gl_VertexID == 1 ? 3.0 : -1.0, gl_VertexID == 2 ? 3.0 : -1.0); uv = vec2(q.x, -q.y) * 0.5 + 0.5; gl_Position = vec4(q, 0, 1); }`
// A plain place to look at an effect: sky, three ridges, sand and a few bamboo stems.
const PLACE = HEAD + `uniform float day; uniform vec2 size;
float H(vec2 p) { uvec2 q = uvec2(ivec2(floor(p))); uint k = q.x * 1597334677u ^ q.y * 3812015801u; k = (k ^ (k >> 15u)) * 2246822519u; return float((k ^ (k >> 13u)) & 65535u) / 65535.0; }
float N(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f); return mix(mix(H(i), H(i + vec2(1, 0)), f.x), mix(H(i + vec2(0, 1)), H(i + 1.0), f.x), f.y); }
void main() {
  vec2 p = vec2(uv.x * size.x / size.y, uv.y);
  vec3 c = mix(mix(vec3(0.085, 0.11, 0.17), vec3(0.36, 0.30, 0.29), uv.y * 1.4), mix(vec3(0.42, 0.55, 0.68), vec3(0.86, 0.80, 0.68), uv.y * 1.4), day);
  for (float k = 0.0; k < 3.0; k++) {
    float edge = 0.36 + 0.09 * k - 0.20 * N(vec2(p.x * (1.6 + k) + k * 17.0, 1.0)) - 0.05 * N(vec2(p.x * 9.0 + k * 7.0, 2.0));
    c = mix(c, mix(vec3(0.17, 0.19, 0.24), vec3(0.52, 0.58, 0.60), day) * (1.0 - 0.24 * k), smoothstep(edge, edge + 0.004, uv.y));
  }
  if (uv.y > 0.60) {
    float far = 1.0 / (uv.y - 0.54);
    vec2 g = vec2((p.x - 0.89) * far, far * 1.4);
    float n = 0.5 * N(g * 1.3) + 0.3 * N(g * 5.0) + 0.2 * N(p * 210.0);
    c = mix(vec3(0.16, 0.14, 0.125), vec3(0.62, 0.52, 0.38), day) * (0.65 + 0.7 * n);
  }
  for (float k = 0.0; k < 9.0; k++) {
    float at = (k < 5.0 ? 0.03 + 0.085 * k : 1.36 + 0.10 * (k - 5.0)) + 0.03 * H(vec2(k, 3.0)), wide = 0.006 + 0.006 * H(vec2(k, 4.0)), foot = 0.66 + 0.16 * H(vec2(k, 5.0));
    float x = (p.x - at - 0.03 * (uv.y - 0.5) * (H(vec2(k, 6.0)) - 0.5)) / wide;
    if (abs(x) < 1.0 && uv.y < foot) { float ring = smoothstep(0.06, 0.0, abs(fract(uv.y * 7.0 + H(vec2(k, 7.0))) - 0.5)); c = mix(vec3(0.085, 0.12, 0.085), vec3(0.30, 0.38, 0.20), day) * (1.15 - 0.6 * x * x - 0.4 * ring + 0.35 * x); }
  }
  result = vec4(c, 1);
}`

const $ = id => document.getElementById(id), canvas = $('view'), gl = canvas.getContext('webgl2', { preserveDrawingBuffer: true })
const EFFECTS = window.CATALOG.effects, made = {}, values = {}
let now = EFFECTS[0], time = 0, last = 0, paused = false, day = 0

function program(text) {
  const p = gl.createProgram()
  for (const [kind, s] of [[gl.VERTEX_SHADER, CORNERS], [gl.FRAGMENT_SHADER, text]]) {
    const one = gl.createShader(kind)
    gl.shaderSource(one, s); gl.compileShader(one)
    if (!gl.getShaderParameter(one, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(one))
    gl.attachShader(p, one)
  }
  gl.linkProgram(p)
  if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p))
  return p
}

// The place is drawn once into a picture, and again only when it changes from dusk to day.
const place = gl.createTexture(), frame = gl.createFramebuffer(), paintPlace = program(PLACE), empty = gl.createVertexArray()
gl.bindVertexArray(empty)
gl.bindTexture(gl.TEXTURE_2D, place)
gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, canvas.width, canvas.height, 0, gl.RGBA, gl.UNSIGNED_BYTE, null)
for (const [k, v] of [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]]) gl.texParameteri(gl.TEXTURE_2D, k, v)
gl.bindFramebuffer(gl.FRAMEBUFFER, frame)
gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, place, 0)
gl.viewport(0, 0, canvas.width, canvas.height)
function setDay(much) {
  day = much
  gl.bindFramebuffer(gl.FRAMEBUFFER, frame); gl.bindTexture(gl.TEXTURE_2D, null); gl.useProgram(paintPlace)
  gl.uniform1f(gl.getUniformLocation(paintPlace, 'day'), day); gl.uniform2f(gl.getUniformLocation(paintPlace, 'size'), canvas.width, canvas.height)
  gl.drawArrays(gl.TRIANGLES, 0, 3)
  gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.bindTexture(gl.TEXTURE_2D, place)
}

function draw(e, seconds, own) {
  if (!made[e.id]) {
    // Every number of effect.json becomes a slider here, and an input of the node in Unreal.
    const names = e.params.map(p => 'in_' + p.name)
    // What an effect gives back: its light, and in w how much of the picture behind it is covered.
    made[e.id] = program(HEAD + 'uniform vec2 in_size; uniform float in_time;\n' + names.map(n => `uniform float ${n};`).join('\n') + '\n' + e.code + `\nvoid main() { vec4 c = Effect(uv, in_size, in_time, ${names.join(', ')}); result = vec4(c.rgb + Picture(uv) * (1.0 - c.a), 1); }`)
  }
  const p = made[e.id]
  gl.useProgram(p)
  gl.uniform2f(gl.getUniformLocation(p, 'in_size'), canvas.width, canvas.height)
  gl.uniform1f(gl.getUniformLocation(p, 'in_time'), seconds)
  for (const k of e.params) gl.uniform1f(gl.getUniformLocation(p, 'in_' + k.name), own[k.name])
  gl.drawArrays(gl.TRIANGLES, 0, 3)
}

function choose(id) {
  now = EFFECTS.find(e => e.id === id) || EFFECTS[0]; time = 0
  values[now.id] ||= Object.fromEntries(now.params.map(p => [p.name, p.default]))
  $('title').textContent = now.title; $('summary').textContent = now.summary; $('error').textContent = ''
  $('list').replaceChildren(...EFFECTS.map(e => { const b = document.createElement('button'); b.textContent = e.title; b.setAttribute('aria-pressed', e === now); b.addEventListener('click', () => { location.hash = e.id }); return b }))
  $('knobs').replaceChildren(...now.params.filter(p => p.name !== 'Mistake').map(p => {
    const l = document.createElement('label'), s = document.createElement('input'), t = document.createElement('small'), b = document.createElement('b')
    Object.assign(s, { type: 'range', min: p.min, max: p.max, step: p.step || 0.01, value: values[now.id][p.name] })
    const say = () => { b.textContent = `${p.name} ${+(+s.value).toFixed(2)}` }
    s.addEventListener('input', () => { values[now.id][p.name] = +s.value; say() }); say(); t.textContent = p.does
    l.append(b, s, t); return l
  }))
  setDay(now.day || 0); $('dark').setAttribute('aria-pressed', !!day)
  wrong()
}
function wrong() {
  const on = values[now.id].Mistake > 0.5
  $('wrong').setAttribute('aria-pressed', on); $('wrong').textContent = on ? 'Show it done right' : 'Show the mistake'
  $('summary').textContent = on ? 'The mistake: ' + now.params.find(p => p.name === 'Mistake').does + '.' : now.summary
}
$('wrong').addEventListener('click', () => { values[now.id].Mistake = values[now.id].Mistake > 0.5 ? 0 : 1; wrong() })
$('stop').addEventListener('click', () => { paused = !paused; $('stop').setAttribute('aria-pressed', paused); $('stop').textContent = paused ? 'Play' : 'Pause' })
$('dark').addEventListener('click', () => { setDay(day ? 0 : 1); $('dark').setAttribute('aria-pressed', !!day) })
const copy = (b, text) => navigator.clipboard.writeText(text).then(() => { const was = b.textContent; b.textContent = 'Copied'; setTimeout(() => { b.textContent = was }, 1200) }, () => { $('error').textContent = 'The browser does not allow copying here. Open the file in the folder effects/' + now.id + ' instead.' })
$('copy').addEventListener('click', e => copy(e.target, now.code))
$('unreal').addEventListener('click', e => copy(e.target, now.unreal))
addEventListener('hashchange', () => choose(location.hash.slice(1)))

choose(location.hash.slice(1))
// For tools/preview.js: one picture at one moment.
window.still = (id, seconds, own = {}) => { const e = EFFECTS.find(x => x.id === id); setDay(e.day || 0); draw(e, seconds, { ...Object.fromEntries(e.params.map(p => [p.name, p.default])), ...own }); return canvas.toDataURL('image/png') }
function loop(ms) {
  const step = Math.min((ms - last) / 1000, 0.1); last = ms
  if (!paused) time += step * $('speed').value
  try { if (!window.HOLD) draw(now, time, values[now.id]) } catch (e) { $('error').textContent = String(e.message); return }
  requestAnimationFrame(loop)
}
requestAnimationFrame(loop)
