// Reads the final timing out of scenes.html (with timeline.js applied) and writes sfx-cues.json:
// one cue per sound effect, timed to the frame where its animation starts.
// Usage: node sfx-cues.mjs     then: python sfx.py
import { createRequire } from 'module';
import { fileURLToPath, pathToFileURL } from 'url';
import path from 'path';
import fs from 'fs';

const { chromium } = createRequire(import.meta.url)('playwright');
const dir = path.dirname(fileURLToPath(import.meta.url));

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
await page.goto(pathToFileURL(path.join(dir, 'scenes.html')).href + '?render=1');

const cues = await page.evaluate(() => {
  const ev = [];
  for (const sc of document.querySelectorAll('.scene')) {
    const s = +sc.dataset.start;
    ev.push(s === 0 ? { t: 0, type: 'impact' } : { t: Math.max(0, s - 0.14), type: 'whoosh' });
    let n = 0; // ticks rise in pitch through a scene: step 1, 2, 3...
    for (const el of sc.querySelectorAll('[data-in]')) {
      const t = s + +el.dataset.in;
      let type = el.dataset.sfx;
      if (type === 'none') continue;
      if (!type) {
        if ((el.dataset.a || 'up') === 'pop') type = 'pop';
        else if (el.matches('.card, .tile, .chat, .bubble-ai, .prompt')) type = 'tick';
        else continue;
      }
      ev.push({ t: +(t + 0.03).toFixed(3), type, n: type === 'tick' ? n++ : 0 });
    }
    for (const el of sc.querySelectorAll('[data-type]')) {
      const [d, cps] = el.dataset.type.split(',').map(Number);
      [...el.dataset.text].forEach((ch, i) => {
        if (ch !== ' ') ev.push({ t: +(s + d + (i + 1) / cps).toFixed(3), type: 'key', n: i });
      });
    }
  }
  return { total: window.TOTAL, cues: ev.sort((a, b) => a.t - b.t) };
});
await browser.close();
fs.writeFileSync(path.join(dir, 'sfx-cues.json'), JSON.stringify(cues, null, 1));
const count = cues.cues.reduce((m, c) => (m[c.type] = (m[c.type] || 0) + 1, m), {});
console.log('wrote sfx-cues.json', count);
