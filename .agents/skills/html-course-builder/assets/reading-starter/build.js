#!/usr/bin/env node
// Dựng bộ bài đọc HTML tương tác của một môn từ các tệp *_Reading.md trong repo.
// Cách dùng: node build.js <thư mục dựng của môn>   (thư mục có course.config.json và activities.js)
const fs = require('fs'), path = require('path'), vm = require('vm'), crypto = require('crypto');
const {createRequire} = require('module');
const {renderGraph} = require('./engine/diagrams');
const {insertCase, createGuides} = require('./engine/figures');
const {createCatalog} = require('./engine/datasets');

const courseDir = path.resolve(process.argv[2] || '.');
function loadMarked() {
  for (const base of [courseDir, __dirname, process.cwd()]) {
    try { return createRequire(path.join(base, 'package.json'))('marked').marked; } catch (error) { if (error.code !== 'MODULE_NOT_FOUND') throw error; }
  }
  throw Error('Chưa có thư viện marked. Chạy "npm install" trong thư mục reading-starter của skill.');
}
const marked = loadMarked();
const engine = name => fs.readFileSync(path.join(__dirname, 'engine', name), 'utf8');
const config = JSON.parse(fs.readFileSync(path.join(courseDir, 'course.config.json'), 'utf8'));
for (const field of ['code', 'title', 'source', 'summary']) if (!config[field]) throw Error('course.config.json thiếu trường ' + field);
const activities = require(path.join(courseDir, 'activities.js'));
const visuals = fs.existsSync(path.join(courseDir, 'visuals.js')) ? require(path.join(courseDir, 'visuals.js')) : {};
const sourceRoot = path.resolve(courseDir, config.source);
const revision = config.revision || new Date().toISOString().slice(0, 10);
const allInOne = config.code + '_All_In_One.html';

const helpers = {};
vm.createContext(helpers);
vm.runInContext(engine('course-helpers.js'), helpers);
const {escapeHtml, wrapLessonSections, createSidebar, createSessionView} = helpers;
const json = value => JSON.stringify(value).replace(/</g, '\\u003c');
const walk = dir => fs.readdirSync(dir, {withFileTypes: true}).flatMap(e => e.isDirectory() ? walk(path.join(dir, e.name)) : [path.join(dir, e.name)]);

/* ---------- Đọc nguồn ---------- */
const sessionDirs = fs.readdirSync(sourceRoot, {withFileTypes: true})
  .map(e => e.isDirectory() && e.name.match(/^Session (\d+) - (.+)$/)).filter(Boolean)
  .map(m => ({number: Number(m[1]), title: m[2], name: m[0]})).sort((a, b) => a.number - b.number);
const data = createCatalog(sourceRoot, sessionDirs, config.disclosure || `Dữ liệu giả định của bộ học liệu ${config.code}, chỉ phục vụ học tập.`);
const insertGuides = createGuides(courseDir, visuals.guides);
const usedDiagrams = {};

function markdownToHtml(markdown, key) {
  const clean = markdown.replace(/^---\n[\s\S]*?\n---\n/, '').replace(/\r/g, '')
    .replace(/\s*\((?:đáp ứng chuẩn đầu ra\s+)?CLO\d+(?:\s*[,;]\s*CLO\d+)*\)/gi, '')
    .replace(/[\p{Extended_Pictographic}\uFE0F]/gu, '')
    .replace(/<div class="overflow-x-auto">\s*([\s\S]*?)\s*<\/div>/g, '$1');
  // Giữ nguyên khối HTML/SVG trong nguồn trước khi phân tích Markdown.
  const raw = [];
  let cursor = 0, text = '';
  while (true) {
    const open = /^<div\b[^>]*>/gm;
    open.lastIndex = cursor;
    const start = open.exec(clean);
    if (!start) { text += clean.slice(cursor); break; }
    text += clean.slice(cursor, start.index);
    const tags = /<\/?div\b[^>]*>/g;
    tags.lastIndex = start.index;
    let depth = 0, end = -1, tag;
    while ((tag = tags.exec(clean))) { depth += tag[0].startsWith('</') ? -1 : 1; if (depth === 0) { end = tags.lastIndex; break; } }
    if (end < 0) throw Error(key + ': có thẻ div chưa đóng trong bài nguồn.');
    raw.push(clean.slice(start.index, end).replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '').replace(/\s+on\w+\s*=\s*(?:"[^"]*"|'[^']*')/gi, '')
      .replace(/>([^<>]+)</g, (all, t) => '>' + t.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>') + '<'));
    text += `\n\nRCRAWBLOCK${raw.length - 1}END\n\n`;
    cursor = end;
  }
  let titleSkipped = false, diagram = 0, blocks = [];
  for (const token of marked.lexer(text, {gfm: true})) {
    if (token.type === 'heading' && token.depth === 1 && !titleSkipped) { titleSkipped = true; continue; }
    if (token.type === 'space' || token.type === 'hr') continue;
    const placeholder = token.raw?.trim().match(/^RCRAWBLOCK(\d+)END$/);
    let html;
    if (placeholder) html = `<div class="source-visualization ai-source-visual">${raw[Number(placeholder[1])]}</div>`;
    else if (token.type === 'code' && token.lang === 'mermaid') html = renderGraph(token.text, key, diagram, visuals.diagrams?.[key]?.[diagram++]);
    else html = marked.parser([token], {gfm: true});
    if (token.type === 'table') html = `<div class="table-scroll" tabindex="0" role="region" aria-label="Bảng nội dung, cuộn ngang để xem đầy đủ">${html.replace('<table>', '<table class="reading-data-table">')}</div>`;
    blocks.push(html.trim());
  }
  usedDiagrams[key] = diagram;
  blocks = insertCase(insertGuides(blocks, key), key, visuals.cases?.[key]);
  return data.linkFiles(wrapLessonSections(blocks).join('\n').replace(/font-size:\s*(?:9|10|11|12)(?:\.\d+)?px\b/g, 'font-size:14px'));
}

const plain = s => s.replace(/<[^>]+>/g, '').replace(/[*`]/g, '').replace(/\s+/g, ' ').trim();
function readLesson(file, session) {
  const id = String(Number(path.basename(file).match(/_L(\d+)_/)?.[1])), key = `S${String(session.number).padStart(2, '0')}_L${id.padStart(2, '0')}`;
  const markdown = fs.readFileSync(file, 'utf8'), designId = `s${session.number}-l${id}`, design = activities[designId];
  if (markdown.includes('\0') || !/^#\s+\S/m.test(markdown)) throw Error(`${file}: tệp nguồn hỏng hoặc thiếu tiêu đề.`);
  if (!design) throw Error(`activities.js chưa có thiết kế cho ${designId}.`);
  const theory = markdown.split(/^##\s+(?=\d+\.)/m).find(part => /^3\./.test(part)) || '';
  const headings = [...theory.matchAll(/^###\s+(\d+\.\d+.*)$/gm)].map(m => plain(m[1]));
  if (headings.length !== design.discoveries.length) throw Error(`${designId}: mục 3 có ${headings.length} tiểu mục nhưng activities.js khai báo ${design.discoveries.length} hoạt động.`);
  design.discoveries = design.discoveries.map((d, i) => ({...d, sourceHeading: headings[i]}));
  design.entry = {submitLabel: 'Lưu và đối chiếu', ...design.entry, isEntry: true};
  return {id, key, designId, design, title: plain(markdown.match(/^#\s+(.+)$/m)[1]).replace(/^Lesson\s*\d+\s*:\s*/i, ''), type: 'Bài đọc', shortLabel: 'Bài đọc ' + id, source: path.relative(sourceRoot, file).split(path.sep).join('/'), sha256: crypto.createHash('sha256').update(markdown).digest('hex'), content: markdownToHtml(markdown, key)};
}
const only = config.sessions && new Set(config.sessions);
const sessions = sessionDirs.filter(s => !only || only.has(s.number)).map(s => ({
  ...s, courseCode: config.code,
  lessons: walk(path.join(sourceRoot, s.name)).filter(f => /_L\d+_.*Reading\.md$/.test(path.basename(f))).sort().map(f => readLesson(f, s))
})).filter(s => s.lessons.length);
if (!sessions.length) throw Error('Không tìm thấy bài đọc *_L<số>_..._Reading.md trong ' + sourceRoot);
const lessons = sessions.flatMap(s => s.lessons);
for (const id of Object.keys(activities)) if (!only && !lessons.some(l => l.designId === id)) throw Error(`activities.js có ${id} nhưng nguồn không có bài này.`);
for (const [key, list] of Object.entries(visuals.diagrams || {})) if (key in usedDiagrams && usedDiagrams[key] !== list.length) throw Error(`${key}: visuals.js khai báo ${list.length} sơ đồ, nguồn có ${usedDiagrams[key]}.`);

/* ---------- Ghép trang ---------- */
const css = ['course-utilities', 'navigation-icons', 'course', 'course-shell', 'visuals', 'instructional-guides', 'active-reading', 'interaction', 'reference-ui', 'font-manrope', 'reading-clone', 'reading-navigation', 'reading-overrides', 'dataset-viewer', 'heading-layout', 'activity-review', 'reading-polish', 'case-visuals'].map(f => engine(f + '.css')).join('\n')
  + (fs.existsSync(path.join(courseDir, 'course.css')) ? fs.readFileSync(path.join(courseDir, 'course.css'), 'utf8') : '');
const clientFiles = ['page', 'connectors', 'activity-support', 'interaction-engine', 'reading-runtime', 'reading-clone', 'reading-workspace', 'heading-layout', 'dataset-viewer'];
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, 'engine', 'rikkei-logo.png')).toString('base64');
const hero = config.hero ? fs.readFileSync(path.join(courseDir, config.hero), 'utf8') : engine('hero.svg');

function overview() {
  return `<div id="view-overview" class="course-view active-view"><section class="overview-hero"><div class="hero-copy"><span class="overview-eyebrow">${escapeHtml(config.eyebrow || 'Rikkei Education')}</span><h1>${escapeHtml(config.code)} · ${escapeHtml(config.title)}</h1><p>${escapeHtml(config.summary)}</p><div class="overview-stats"><span>${sessions.length} buổi có bài đọc</span><span>${lessons.length} bài đọc</span></div></div></section><section class="curriculum"><h2>Lộ trình bài đọc</h2><p>Chọn buổi học để mở bài. Số buổi và thứ tự bài đọc giữ theo tài liệu nguồn.</p><div class="session-grid">${sessions.map(s => `<button class="session-card" onclick="showSession(${s.number})"><div class="session-card-top"><span class="session-number">${String(s.number).padStart(2, '0')}</span><span class="session-kind">LÝ THUYẾT</span></div><h3>${escapeHtml(s.title)}</h3><p>${s.lessons.length} bài đọc${config.companies?.[s.number] ? ' · ' + escapeHtml(config.companies[s.number]) : ''}</p><span class="ai-open-session">Mở bài học <span aria-hidden="true">↗</span></span></button>`).join('')}</div></section></div>`;
}
function page(items, initial) {
  const title = initial ? `${config.code} · Bài ${initial.number}.${initial.id} · ${initial.title.replace(/\.$/, '')}` : `${config.code} · ${config.title}`;
  const home = '../../../' + allInOne;
  const views = items.map(s => initial ? createSessionView(s).replace(`<button onclick="showView('view-overview')" class="course-return">← Danh sách Session</button>`, () => `<a class="course-return" href="${home}#s${s.number}-l${initial.id}">← Danh sách Session</a>`) : createSessionView(s)).join('');
  const boot = {RC_COURSE: {code: config.code, title: config.title}, RC_SESSIONS: Object.fromEntries(items.map(s => [s.number, s.lessons.map(l => l.id)])), RC_CONTINUOUS: true, RC_ACTIVE: Object.fromEntries(items.flatMap(s => s.lessons.map(l => [l.designId, l.design]))), RC_FILES: data.bundle(items), ...(initial && {RC_INITIAL: {number: initial.number, id: initial.id}})};
  const scripts = `<script>${Object.entries(boot).map(([name, value]) => `window.${name}=${json(value)};`).join('')}</script>` + clientFiles.map(f => `<script>${engine(f + '.js')}</script>`).join('');
  return `<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light only"><title>${escapeHtml(title)}</title><meta name="description" content="${escapeHtml(config.summary)}"><meta name="reading-revision" content="${escapeHtml(revision)}"><script>window.RC_INITIAL_HASH=location.hash;</script><style>${css}</style></head>
<body class="reading-shell${initial ? ' is-standalone' : ''}">
${engine('icons.svg')}<template id="reference-cover-art">${hero}</template>
<header class="bg-white border-b border-gray-200" style="display:flex;position:sticky;top:0;background:rgba(255,255,255,.96);z-index:40;gap:1rem;align-items:center">${initial ? '' : `<button id="session-menu-trigger" type="button" aria-label="Danh sách buổi học" onclick="openSessionMenu()" aria-controls="sidebar" aria-expanded="false" onmouseenter="openSessionMenu()" onmouseleave="scheduleSessionMenuClose()"><span>Danh sách buổi học</span></button>`}<a id="course-brand" href="${initial ? home : '#overview'}" ${initial ? '' : `onclick="event.preventDefault();showView('view-overview')"`} aria-label="Rikkei Education, tổng quan ${escapeHtml(config.code)}"><span class="rikkei-wordmark"><img class="rikkei-logo-img" src="${logo}" alt="Rikkei Education" width="596" height="208"></span><span class="course-code">${escapeHtml(config.code)}</span></a></header>
${initial ? '' : `<aside id="sidebar" aria-label="Danh sách buổi học" onmouseenter="openSessionMenu()" onmouseleave="scheduleSessionMenuClose()"><button onclick="showView('view-overview')" class="course-return">← Tổng quan môn học</button>${createSidebar(sessions)}</aside>`}
<main>${initial ? '' : overview()}${views}</main>
<footer class="course-footnote">Rikkei Education • ${escapeHtml(config.code)} • ${escapeHtml(config.title)}</footer>
<dialog id="guide-lightbox" aria-labelledby="guide-lightbox-title"><div class="guide-lightbox-header"><strong id="guide-lightbox-title">Hình hướng dẫn thao tác</strong><button type="button" onclick="document.getElementById('guide-lightbox').close()" aria-label="Đóng ảnh hướng dẫn">Đóng ×</button></div><p class="guide-pan-hint">Cuộn ngang hoặc dọc để xem toàn bộ ảnh. Nhấn Escape để đóng.</p><div class="guide-zoom-stage"></div></dialog>
<button id="btn-back-to-top" onclick="scrollToTop()" title="Lên đầu trang" aria-label="Lên đầu trang" style="position:fixed;bottom:24px;right:24px;width:44px;height:44px;border:0;border-radius:50%;background:#b91c1c;color:white;z-index:30" hidden>↑</button>
${scripts}</body></html>`;
}

/* ---------- Ghi kết quả ---------- */
fs.writeFileSync(path.join(courseDir, allInOne), page(sessions));
const manifest = {code: config.code, title: config.title, revision, source: config.source, combined: allInOne, lessons: []};
for (const s of sessions) for (const l of s.lessons) {
  const relative = `readings/Session_${String(s.number).padStart(2, '0')}/Lesson_${l.id.padStart(2, '0')}/${path.basename(l.source).replace(/\.md$/, '.html')}`;
  fs.mkdirSync(path.dirname(path.join(courseDir, relative)), {recursive: true});
  fs.writeFileSync(path.join(courseDir, relative), page([{...s, lessons: [l]}], {number: s.number, id: l.id, title: l.title}));
  manifest.lessons.push({id: l.designId, title: l.title, source: l.source, sha256: l.sha256, html: relative, activities: [l.design.entry, ...l.design.discoveries].map(a => a.type), diagrams: usedDiagrams[l.key]});
}
manifest.datasets = Object.values(data.catalog).map(({source, sha256, bytes}) => ({source, sha256, bytes}));
fs.writeFileSync(path.join(courseDir, 'course-manifest.json'), JSON.stringify(manifest, null, 2) + '\n');
console.log(`${config.code}: đã dựng ${lessons.length} bài riêng và ${allInOne}.`);
