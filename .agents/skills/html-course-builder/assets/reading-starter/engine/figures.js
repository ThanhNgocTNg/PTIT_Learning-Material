// Hình tình huống (mục 4) và ảnh hướng dẫn thao tác. Nội dung lấy từ visuals.js của môn.
const fs = require('fs'), path = require('path');
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const number = n => Number(n).toLocaleString('vi-VN', {maximumFractionDigits: 2});

// Ba khối dựng sẵn; khi quan hệ khác đi, tự viết HTML/SVG trong visuals.js.
const grid = rows => `<div class="ai-case-grid">${rows.map(([title, text]) => `<section><h5>${esc(title)}</h5><p>${esc(text)}</p></section>`).join('')}</div>`;
const bars = (rows, max, unit) => `<div class="ai-case-bars" role="group" aria-label="${esc(unit)}">${rows.map(([label, value, display, tone = 'blue']) => `<div class="ai-case-bar-row"><div><span>${esc(label)}</span><strong>${esc(display ?? number(value))}</strong></div><div class="ai-case-bar-track" aria-hidden="true"><i class="${tone}" style="width:${value / max * 100}%"></i></div></div>`).join('')}<p class="ai-case-axis"><span>0</span><span>${number(max)} ${esc(unit)}</span></p></div>`;
const highlight = text => `<p class="ai-case-highlight">${esc(text)}</p>`;

function renderCase(key, c) {
  return `<figure class="source-visualization ai-case" data-case-key="${key}"><figcaption>${esc(c.title)}</figcaption><p class="ai-case-lead">${esc(c.lead)}</p><div class="ai-case-body">${c.body({grid, bars, highlight, esc, number})}</div><p class="ai-case-source">${esc(c.note || 'Dữ liệu tình huống giả định')}${c.file ? ` · <code>${esc(c.file)}</code>` : ''}</p></figure>`;
}

// Đặt hình ngay sau bảng/đoạn nguồn có chuỗi c.after; nếu không khai báo thì sau bảng cuối của mục 4.
function insertCase(blocks, key, c) {
  if (!c) return blocks;
  const start = blocks.findIndex(b => /^<h2[^>]*>\s*4\./.test(b));
  if (start < 0) throw Error(`${key}: không tìm thấy mục 4 để đặt hình tình huống.`);
  let end = blocks.findIndex((b, i) => i > start && /^<h2\b/.test(b));
  if (end < 0) end = blocks.length;
  let at = -1;
  for (let i = start; i < end; i++) {
    if (c.after ? blocks[i].replace(/<[^>]*>/g, '').includes(c.after) : blocks[i].includes('<table')) at = i;
  }
  if (c.after && at < 0) throw Error(`${key}: không thấy đoạn nguồn "${c.after}" để đặt hình.`);
  const out = [...blocks];
  out.splice(at < 0 ? end : at + 1, 0, renderCase(key, c));
  return out;
}

function createGuides(courseDir, guides = []) {
  const file = path.join(courseDir, 'images', 'provenance.json');
  const provenance = guides.length ? JSON.parse(fs.readFileSync(file, 'utf8')) : {}, cache = new Map();
  function render(g) {
    const meta = provenance[g.image], where = `${g.lesson} · ${g.title}`;
    if (!meta) throw Error(`${where}: ảnh ${g.image} chưa có trong images/provenance.json.`);
    for (const field of ['file', 'width', 'height', 'source', 'captureDate']) if (!meta[field]) throw Error(`${where}: provenance.json thiếu ${field}.`);
    if (!cache.has(g.image)) cache.set(g.image, `data:image/${/\.png$/i.test(meta.file) ? 'png' : 'jpeg'};base64,` + fs.readFileSync(path.join(courseDir, 'images', meta.file)).toString('base64'));
    const crop = g.crop || [0, 0, meta.width, meta.height], [cx, cy, cw, ch] = crop;
    if (cx < 0 || cy < 0 || cx + cw > meta.width || cy + ch > meta.height) throw Error(`${where}: vùng cắt vượt khung ảnh.`);
    const marks = g.steps.map(([, rect], i) => {
      if (!rect) return '';
      const [x, y, w, h] = rect;
      if (x < cx || y < cy || x + w > cx + cw || y + h > cy + ch) throw Error(`${where}: khung số ${i + 1} nằm ngoài ảnh.`);
      return `<g class="guide-mark" data-step-index="${i + 1}"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="5"/><circle cx="${x + 10}" cy="${y + 10}" r="12"/><text x="${x + 10}" y="${y + 14}">${i + 1}</text></g>`;
    }).join('');
    const route = g.path || [];
    return `<figure class="instruction-guide" data-guide-section="${esc(g.section)}" data-guide-image="${esc(g.image)}"><figcaption><span class="guide-kicker">HÌNH THAO TÁC TỪNG BƯỚC</span><strong>${esc(g.title)}</strong></figcaption>${route.length ? `<p class="guide-click-path" aria-label="Đường dẫn đến thao tác trong ảnh">${route.map((label, i) => `${i ? '<span aria-hidden="true">→</span>' : ''}<b>${esc(label)}</b>`).join('')}</p>` : ''}<button type="button" class="guide-image-button" onclick="openGuideImage(this)" aria-label="Phóng to ảnh: ${esc(g.title)}"><svg class="guide-image-canvas" xmlns="http://www.w3.org/2000/svg" viewBox="${crop.join(' ')}" width="${cw}" height="${ch}" style="width:${cw}px" role="img" aria-label="${esc(g.title)}; các khung số tương ứng với các bước bên dưới"><image href="${cache.get(g.image)}" width="${meta.width}" height="${meta.height}"/>${marks}</svg><span class="guide-zoom-hint">Nhấn để mở lớn · Có thể cuộn ảnh trên điện thoại</span></button><ol class="guide-steps">${g.steps.map(([s], i) => `<li><b>${i + 1}</b><p>${esc(s)}</p></li>`).join('')}</ol><p class="guide-expected"><strong>Kết quả cần thấy</strong>${esc(g.expected)}</p>${g.formula ? `<pre class="guide-formula"><code>${esc(g.formula)}</code></pre>` : ''}<p class="guide-note">${esc(g.note || `Ảnh chụp ngày ${meta.captureDate}; nội dung ví dụ là dữ liệu giả định.`)}</p><p class="guide-source"><a href="${esc(meta.source)}" target="_blank" rel="noopener noreferrer">Nguồn ảnh và hướng dẫn chính thức</a></p></figure>`;
  }
  // Ảnh đứng cuối tiểu mục tương ứng, sau phần giải thích.
  return function insertGuides(blocks, key) {
    const selected = guides.filter(g => g.lesson === key), out = [];
    let current = '', placed = 0;
    const flush = () => selected.filter(g => g.section === current).forEach(g => { out.push(render(g)); placed++; });
    for (const block of blocks) {
      if (/^<h[23]\b/.test(block)) { flush(); current = block.replace(/<[^>]*>/g, '').trim().match(/^(\d+(?:\.\d+)?)/)?.[1] || ''; }
      out.push(block);
    }
    flush();
    if (placed !== selected.length) throw Error(`${key}: có ảnh hướng dẫn trỏ tới tiểu mục không tồn tại.`);
    return out;
  };
}
module.exports = {insertCase, createGuides};
