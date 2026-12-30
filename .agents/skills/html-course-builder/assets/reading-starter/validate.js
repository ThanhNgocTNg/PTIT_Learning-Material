#!/usr/bin/env node
// Kiểm tra bộ HTML đã dựng: node validate.js <thư mục dựng của môn> [--browser]
const fs = require('fs'), path = require('path'), vm = require('vm'), crypto = require('crypto');
const args = process.argv.slice(2), courseDir = path.resolve(args.find(a => !a.startsWith('--')) || '.');
const config = JSON.parse(fs.readFileSync(path.join(courseDir, 'course.config.json'), 'utf8'));
const manifest = JSON.parse(fs.readFileSync(path.join(courseDir, 'course-manifest.json'), 'utf8'));
const activities = require(path.join(courseDir, 'activities.js')), sourceRoot = path.resolve(courseDir, config.source);
const errors = [], warnings = [], fail = m => errors.push(m), warn = m => warnings.push(m);
const hash = file => crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
const types = new Set(['sorting', 'matching', 'redact', 'rewrite', 'builder', 'branch', 'cloze', 'timeline', 'errorhunt', 'contrast', 'hotspots', 'flashcards', 'budget', 'experiment', 'calculation', 'reading']);

function checkActivity(where, a) {
  if (!types.has(a.type)) return fail(`${where}: loại hoạt động "${a.type}" chưa được hỗ trợ.`);
  if (a.type === 'reading') return;
  if (!a.title) fail(`${where}: thiếu tiêu đề hoạt động.`);
  if (!a.hint) fail(`${where}: thiếu gợi ý riêng (hint).`);
  if (a.type === 'cloze' && (a.sentence.match(/\[\[\d+\]\]/g) || []).length !== a.blanks.length) fail(`${where}: số ô trống không khớp số đáp án.`);
  if (a.type === 'branch' && !(a.paths.some(p => p.correct) && a.paths.every(p => p.choices.length))) fail(`${where}: tình huống rẽ nhánh cần ít nhất một hướng phù hợp và lựa chọn tiếp theo cho mọi hướng.`);
  if (a.type === 'matching' && new Set(a.right).size !== a.right.length) fail(`${where}: ghép cặp có hai đáp án trùng nhau; hãy đổi sang phân loại.`);
}
let previous = '';
for (const lesson of manifest.lessons) {
  const design = activities[lesson.id], file = path.join(courseDir, lesson.html);
  for (const field of ['purpose', 'context', 'steps', 'deliverable', 'followUp']) if (!design.entry.brief?.[field]?.length) fail(`${lesson.id}: hoạt động mở đầu thiếu brief.${field}.`);
  checkActivity(lesson.id + ' mở đầu', design.entry);
  design.discoveries.forEach((d, i) => checkActivity(`${lesson.id} mục 3.${i + 1}`, d));
  if (design.entry.type === previous) warn(`${lesson.id}: hoạt động mở đầu trùng dạng "${previous}" với bài liền trước.`);
  previous = design.entry.type;
  if (hash(path.join(sourceRoot, lesson.source)) !== lesson.sha256) fail(`${lesson.id}: bài nguồn đã đổi sau khi dựng; hãy dựng lại.`);
  checkHtml(file, lesson.id);
}
function checkHtml(file, name) {
  if (!fs.existsSync(file)) return fail(name + ': thiếu tệp ' + file);
  const html = fs.readFileSync(file, 'utf8');
  for (const s of html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)) try { new vm.Script(s[1]); } catch (e) { fail(`${name}: lỗi cú pháp JavaScript (${e.message}).`); }
  if (/(?:<(?:script|img|iframe)[^>]+src|<link[^>]+href)=["']https?:/i.test(html)) fail(name + ': còn tài nguyên tải từ mạng.');
  if (/&lt;div\b/.test(html.replace(/<script[\s\S]*?<\/script>/g, ''))) fail(name + ': có khối HTML bị in ra thành chữ.');
  if (/\bCLO\d+\b/.test(html.replace(/<script[\s\S]*?<\/script>/g, ''))) warn(name + ': còn hiển thị mã CLO.');
}
checkHtml(path.join(courseDir, manifest.combined), 'Bản tổng hợp');
for (const d of manifest.datasets) if (hash(path.join(sourceRoot, d.source)) !== d.sha256) fail('Tệp dữ liệu đã đổi sau khi dựng: ' + d.source);

function loadPlaywright() {
  try { return require('playwright'); } catch {}
  try { // bản cài chung trên máy (npm install -g)
    const root = require('child_process').execSync('npm root -g', {stdio: ['ignore', 'pipe', 'ignore']}).toString().trim();
    return require(path.join(root, 'playwright'));
  } catch { return null; }
}
async function openBrowser() {
  const playwright = loadPlaywright();
  if (!playwright) return null;
  const chromePath = [process.env.CHROME_PATH, '/opt/pw-browsers/chromium'].find(p => p && fs.existsSync(p));
  for (const options of [{}, chromePath && {executablePath: chromePath}, {channel: 'chrome'}, {channel: 'msedge'}].filter(Boolean)) {
    try { return await playwright.chromium.launch(options); } catch {}
  }
  return null;
}
async function browserChecks() {
  const browser = await openBrowser();
  if (!browser) return fail('Không mở được trình duyệt nên chưa kiểm bố cục. Chạy: npm run setup-browser, hoặc đặt CHROME_PATH tới Chrome trên máy.');
  const shots = path.join(courseDir, '.work', 'screens');
  fs.mkdirSync(shots, {recursive: true});
  const targets = [{id: 'tong-hop', html: manifest.combined}, ...manifest.lessons];
  for (const {id, html} of targets) for (const width of [1440, 768, 390]) {
    const page = await browser.newPage({viewport: {width, height: 900}});
    page.on('pageerror', e => fail(`${id} @${width}: ${e.message}`));
    await page.goto('file://' + path.join(courseDir, html).split(path.sep).map(encodeURIComponent).join('/').replace(/^([A-Za-z])%3A/, '/$1:'));
    await page.evaluate(() => document.fonts.ready);
    const state = await page.evaluate(() => ({overflow: document.documentElement.scrollWidth - innerWidth, panels: document.querySelectorAll('.lesson-panel').length, ready: document.querySelectorAll('.lesson-panel[data-guided-ready]').length, font: document.fonts.check('16px Manrope')}));
    if (state.overflow > 1) fail(`${id} @${width}: trang tràn ngang ${state.overflow}px.`);
    if (state.ready !== state.panels) fail(`${id} @${width}: ${state.panels - state.ready} bài chưa khởi tạo hoạt động.`);
    if (!state.font) fail(`${id} @${width}: chưa nạp được phông Manrope.`);
    await page.screenshot({path: path.join(shots, `${id}-${width}.png`), fullPage: true});
    await page.close();
  }
  await browser.close();
  console.log('Ảnh chụp để xem bằng mắt: ' + shots);
}
(async () => {
  if (args.includes('--browser')) await browserChecks();
  warnings.forEach(w => console.log('LƯU Ý: ' + w));
  errors.forEach(e => console.error('LỖI: ' + e));
  console.log(`${config.code}: ${manifest.lessons.length} bài, ${errors.length} lỗi, ${warnings.length} lưu ý${args.includes('--browser') ? '' : ' (chưa kiểm trên trình duyệt)'}.`);
  process.exitCode = errors.length ? 1 : 0;
})();
