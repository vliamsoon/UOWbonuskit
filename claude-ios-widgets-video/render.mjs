// Renders scenes.html to claude-ios-widgets-reel.mp4 (1080x1920, 30 fps) and cover.png.
// Usage: node render.mjs     (needs Playwright with Chromium, and ffmpeg on PATH)
import { createRequire } from 'module';
import { spawn } from 'child_process';
import { fileURLToPath, pathToFileURL } from 'url';
import path from 'path';
import fs from 'fs';

const { chromium } = createRequire(import.meta.url)('playwright');
const dir = path.dirname(fileURLToPath(import.meta.url));
const FPS = 30;
const out = path.join(dir, 'claude-ios-widgets-reel.mp4');

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
await page.goto(pathToFileURL(path.join(dir, 'scenes.html')).href + '?render=1');
await page.evaluate(() => document.fonts.ready);
const total = await page.evaluate(() => window.TOTAL);
const frames = Math.round(total * FPS);

// Audio: narration from voiceover.py (normalised to -16 LUFS for social media) plus the sound
// effects from sfx.py, mixed under it. Either can be missing; with neither the track is silent.
const vo = path.join(dir, 'voiceover.wav'), fx = path.join(dir, 'sfx.flac');
function audioArgs(firstInput) { // -> { inputs, filter, map }
  const ins = [], parts = [], labels = [];
  let k = firstInput;
  if (fs.existsSync(vo)) { ins.push('-i', vo); parts.push(`[${k++}:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-1.5:LRA=11[vo]`); labels.push('[vo]'); }
  if (fs.existsSync(fx)) { ins.push('-i', fx); parts.push(`[${k++}:a]aresample=48000,aformat=channel_layouts=stereo[fx]`); labels.push('[fx]'); }
  if (!labels.length) return { inputs: ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo'], filter: [], map: `${firstInput}:a` };
  parts.push(`${labels.join('')}amix=inputs=${labels.length}:duration=longest:normalize=0,alimiter=limit=0.95:level=false,aresample=48000,apad[a]`);
  return { inputs: ins, filter: ['-filter_complex', parts.join(';')], map: '[a]' };
}
const audio = audioArgs(1);
const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error',
  '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
  ...audio.inputs, ...audio.filter,
  '-map', '0:v', '-map', audio.map, '-shortest',
  '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS),
  '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
const done = new Promise((res, rej) => ff.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg exit ' + c))));

for (let i = 0; i < frames; i++) {
  await page.evaluate(t => window.setTime(t), i / FPS);
  const buf = await page.screenshot({ type: 'png' });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (i % 150 === 0) console.log(`frame ${i}/${frames}`);
}
ff.stdin.end();
await done;

await page.evaluate(() => window.setTime(4.2));
await page.screenshot({ path: path.join(dir, 'cover.png') });
await browser.close();
console.log('wrote', out);
