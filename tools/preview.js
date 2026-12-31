// Makes the moving pictures of the lessons: node tools/preview.js [effect ...]. Needs Playwright and ffmpeg. STILL=0.5 writes one picture at that second instead, for a quick look.
const fs = require('fs'), os = require('os'), path = require('path'), { execFileSync } = require('child_process'), { chromium } = require('playwright')
const root = path.join(__dirname, '..'), all = JSON.parse(fs.readFileSync(path.join(root, 'catalog.json'), 'utf8')).effects
const want = all.filter(e => process.argv.length < 3 || process.argv.includes(e.id)), RATE = 20
;(async () => {
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage()
  p.on('pageerror', e => { console.error(String(e)); process.exitCode = 1 })
  await p.addInitScript(() => { window.HOLD = true })
  await p.goto('file://' + path.join(root, 'viewer', 'index.html'))
  await p.evaluate(() => { const v = document.getElementById('view'); v.width = 1280; v.height = 720 })
  const shot = async (e, t, wrong, file) => fs.writeFileSync(file, Buffer.from((await p.evaluate(([id, t, m]) => window.still(id, t, { Mistake: m }), [e.id, t, wrong])).split(',')[1], 'base64'))
  for (const e of want) for (const [name, wrong] of [['right', 0], ['mistake', 1]]) {
    if (process.env.STILL !== undefined) { fs.mkdirSync('/tmp/stills', { recursive: true }); await shot(e, +(process.env.STILL || e.still), wrong, `/tmp/stills/${e.id}-${name}.png`); continue }
    const folder = fs.mkdtempSync(path.join(os.tmpdir(), 'effect-'))
    // Noise fills the whole picture, and as a film it would be 14 MB. One picture is enough.
    for (let k = 0; k < (e.kind === 'picture' ? 1 : e.seconds * RATE); ++k) await shot(e, k / RATE + 0.001, wrong, path.join(folder, String(k).padStart(4, '0') + '.png'))
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-r', RATE, '-i', path.join(folder, '%04d.png'), '-vf', 'scale=640:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=96:stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4', path.join(root, 'effects', e.id, name + '.gif')])
    fs.rmSync(folder, { recursive: true })
  }
  await b.close()
})()
