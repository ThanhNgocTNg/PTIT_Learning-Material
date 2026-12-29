// node stills.mjs <public> <ra> mãCâu:vịTrí ...   vị trí 0..1 trong câu, lớn hơn 1 là khoảng nghỉ sau câu
import {bundle} from '@remotion/bundler'; import {openBrowser, renderStill, selectComposition} from '@remotion/renderer'; import fs from 'fs';
const [, , pub, out, ...ids] = process.argv, browserExecutable = process.env.CHROME || null;
const L = JSON.parse(fs.readFileSync('src/lesson/lines.json')); let a = 0; for (const l of L) { l.from = a; l.len = Math.round((l.dur + l.pause) * 30); a += l.len; }
const serveUrl = await bundle({entryPoint: process.cwd() + '/src/index.tsx', publicDir: pub}); const puppeteerInstance = await openBrowser('chrome', {browserExecutable});
const composition = await selectComposition({serveUrl, id: 'Lesson', browserExecutable, puppeteerInstance}); fs.rmSync(out, {recursive: true, force: true}); fs.mkdirSync(out, {recursive: true});
let k = 0; const W = async () => { while (k < ids.length) { const n = k++, [i, p] = ids[n].split(':'), l = L.find((x) => x.id === i); const frame = Math.min(l.from + l.len - 1, Math.round(l.from + l.dur * 30 * parseFloat(p))); await renderStill({serveUrl, composition, frame, scale: 0.5, output: `${out}/${String(n).padStart(3, '0')}_${i}_${p}.png`, browserExecutable, puppeteerInstance}); } };
await Promise.all([W(), W(), W(), W()]); console.log(ids.length, 'ảnh trong', out, '|', (a / 30 / 60).toFixed(1), 'phút'); process.exit(0);
