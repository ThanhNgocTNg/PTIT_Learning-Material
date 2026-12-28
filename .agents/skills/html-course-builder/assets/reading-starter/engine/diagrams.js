// Dựng sơ đồ Mermaid dạng đơn giản (nút + mũi tên -->) thành HTML/SVG tĩnh, không cần mạng.
// Kiểu trình bày do từng môn khai báo trong visuals.js; dựng dừng lại nếu thiếu khai báo hoặc mất nút.
const esc = v => String(v).replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#039;'}[c]));

function parseGraph(source) {
  const nodes = new Map(), edges = [], decisions = new Set();
  function parseNode(text) {
    const m = text.trim().match(/^([A-Za-z]\w*)([\s\S]*)$/u);
    if (!m) throw Error('Nút Mermaid chưa hỗ trợ: ' + text);
    const id = m[1], tail = m[2].trim();
    if (tail) {
      const box = tail.match(/^\[\s*"?([\s\S]*?)"?\s*\]$/) || tail.match(/^\(\s*"?([\s\S]*?)"?\s*\)$/), choice = tail.match(/^\{\s*"?([\s\S]*?)"?\s*\}$/);
      if (!box && !choice) throw Error('Nút Mermaid chưa hỗ trợ: ' + text);
      nodes.set(id, (box || choice)[1]);
      if (choice) decisions.add(id);
    } else if (!nodes.has(id)) nodes.set(id, '');
    return id;
  }
  for (const raw of source.trim().split('\n').slice(1)) {
    const line = raw.trim().replace(/;$/, '');
    if (!line || line.startsWith('%%') || /^(style|classDef|class)\b/.test(line)) continue;
    const parts = line.split('-->');
    if (parts.length < 2) throw Error('Dòng Mermaid chưa hỗ trợ: ' + line + ' (khai báo {title, render} trong visuals.js để tự vẽ hình này)');
    let from = parseNode(parts[0]);
    for (let rest of parts.slice(1)) {
      rest = rest.trim();
      let label = '';
      if (rest.startsWith('|')) {
        const end = rest.indexOf('|', 1);
        if (end < 0) throw Error('Nhãn mũi tên chưa đóng: ' + line);
        label = rest.slice(1, end).replace(/^"|"$/g, '');
        rest = rest.slice(end + 1).trim();
      }
      const to = parseNode(rest);
      edges.push({from, to, label});
      from = to;
    }
  }
  for (const [id, label] of nodes) if (!label) throw Error('Nút chưa có nhãn: ' + id);
  return {nodes, edges, decisions};
}

function renderGraph(source, key, index, design) {
  if (!design) throw Error(`${key}: sơ đồ thứ ${index + 1} chưa có kiểu trình bày trong visuals.js (diagrams).`);
  if (typeof design.render === 'function') return `<figure class="source-visualization ai-visual" data-visual-design="custom" data-source-key="${key}-${index + 1}"><figcaption>${esc(design.title)}</figcaption><div class="ai-visual-body">${design.render(source, {esc})}</div></figure>`;
  const [style, title] = design, {nodes, edges, decisions} = parseGraph(source);
  const node = id => `<div class="ai-node${decisions.has(id) ? ' ai-decision' : ''}" data-flow-node="${id}"><span>${esc(nodes.get(id)).replace(/&lt;br\s*\/?\s*&gt;|\\n/gi, '<br>')}</span></div>`;
  const link = e => `<div class="ai-edge" data-flow-edge="${e.from}->${e.to}"><span aria-hidden="true">↓</span>${e.label ? `<strong>${esc(e.label)}</strong>` : ''}</div>`;
  const outgoing = id => edges.filter(e => e.from === id);
  const shared = [...nodes.keys()].filter(id => edges.filter(e => e.to === id).length > 1), drawn = new Set();
  function tree(id) {
    if (drawn.has(id)) throw Error(`${key}: sơ đồ có vòng lặp tại nút ${id}; hãy vẽ riêng hình này trong visuals.js.`);
    drawn.add(id);
    const children = outgoing(id);
    let html = node(id);
    if (children.length === 1) { html += link(children[0]); if (!shared.includes(children[0].to)) html += tree(children[0].to); }
    if (children.length > 1) html += `<div class="ai-branches count-${children.length}">${children.map(e => `<div class="ai-lane">${link(e)}${shared.includes(e.to) ? '' : tree(e.to)}</div>`).join('')}</div>`;
    return html;
  }
  let body = [...nodes.keys()].filter(id => !edges.some(e => e.to === id)).map(tree).join('');
  for (const id of shared) if (!drawn.has(id)) body += `<div class="ai-convergence">${tree(id)}</div>`;
  if (drawn.size !== nodes.size) throw Error(`${key}: sơ đồ thứ ${index + 1} bị mất nút (có thể do vòng lặp).`);
  if (!shared.length && edges.every(e => outgoing(e.from).length === 1)) {
    body = `<ol class="ai-sequence">${[...nodes.keys()].map((id, i) => `<li><b class="ai-step" aria-hidden="true">${String(i + 1).padStart(2, '0')}</b>${node(id)}${outgoing(id).map(link).join('')}</li>`).join('')}</ol>`;
  }
  return `<figure class="source-visualization ai-visual ai-${style}" data-visual-design="${style}" data-source-key="${key}-${index + 1}"><figcaption>${esc(title)}</figcaption><div class="ai-visual-body">${body}</div></figure>`;
}
module.exports = {parseGraph, renderGraph};
