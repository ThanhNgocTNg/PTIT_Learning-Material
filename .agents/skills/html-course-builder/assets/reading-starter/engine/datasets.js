// Đọc tệp trong "Session NN - .../Datasets"; bản tải xuống trong HTML khớp từng byte với tệp nguồn.
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));

function parseCsv(text) {
  const rows = [], source = text.replace(/^\uFEFF/, '');
  let row = [], cell = '', quoted = false;
  for (let i = 0; i < source.length; i++) {
    const ch = source[i];
    if (quoted) {
      if (ch === '"' && source[i + 1] === '"') { cell += '"'; i++; }
      else if (ch === '"') quoted = false;
      else cell += ch;
    } else if (ch === '"') quoted = true;
    else if (ch === ',') { row.push(cell); cell = ''; }
    else if (ch === '\n') { row.push(cell); rows.push(row); row = []; cell = ''; }
    else if (ch !== '\r') cell += ch;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  return rows.filter(r => r.length > 1 || r[0] !== '');
}

function createCatalog(sourceRoot, sessionDirs, disclosure) {
  const catalog = {};
  for (const {number, name} of sessionDirs) {
    const folder = path.join(sourceRoot, name, 'Datasets');
    if (!fs.existsSync(folder)) continue;
    const names = fs.readdirSync(folder).filter(f => /\.(csv|md)$/i.test(f)).sort();
    const dictionaryName = names.find(f => /DATA_DICTIONARY/i.test(f));
    const dictionary = dictionaryName ? fs.readFileSync(path.join(folder, dictionaryName), 'utf8') : 'Buổi học này chưa có tệp từ điển dữ liệu.';
    const files = names.filter(f => f !== dictionaryName);
    for (const file of files) {
      if (catalog[file]) throw Error('Hai buổi có tệp dữ liệu trùng tên: ' + file);
      const bytes = fs.readFileSync(path.join(folder, file)), csv = /\.csv$/i.test(file);
      const entry = {name: file, kind: csv ? 'csv' : 'markdown', session: number, bytes: bytes.length, sha256: crypto.createHash('sha256').update(bytes).digest('hex'), source: `${name}/Datasets/${file}`, disclosure, download: `data:text/${csv ? 'csv' : 'markdown'};charset=utf-8;base64,` + bytes.toString('base64'), supporting: files.filter(f => f !== file)};
      if (csv) { const [headers, ...rows] = parseCsv(bytes.toString('utf8')); Object.assign(entry, {headers, rows, dictionary, dictionaryName}); }
      else entry.text = bytes.toString('utf8');
      catalog[file] = entry;
    }
  }
  return {
    catalog,
    linkFiles: html => html.replace(/<code>(?:Datasets\/)?([\w.-]+\.(?:csv|md))<\/code>/g, (all, name) => catalog[name] ? `<button type="button" class="reading-file-link" data-reading-file="${esc(name)}" aria-label="Xem nội dung tệp ${esc(name)}"><code>${esc(name)}</code></button>` : all),
    bundle(sessions) {
      const names = new Set();
      for (const s of sessions) for (const l of s.lessons) for (const m of l.content.matchAll(/data-reading-file="([^"]+)"/g)) names.add(m[1]);
      for (const name of [...names]) for (const related of catalog[name].supporting) names.add(related);
      return Object.fromEntries([...names].map(name => [name, catalog[name]]));
    }
  };
}
module.exports = {createCatalog, parseCsv};
