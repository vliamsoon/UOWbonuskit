// Renders scenes.html to claude-ios-widgets-reel.mp4 (1080x1920, 30 fps) and cover.png.
// Usage: node render.mjs     (needs Playwright with Chromium, and ffmpeg on PATH)
import { createRequire } from 'module';
import { spawn } from 'child_process';
import { fileURLToPath, pathToFileURL } from 'url';
import path from 'path';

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

const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error',
  '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
  '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo',
  '-map', '0:v', '-map', '1:a', '-shortest',
  '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', String(FPS),
  '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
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
