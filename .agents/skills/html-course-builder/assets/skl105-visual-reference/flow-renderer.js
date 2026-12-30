// Render the simple, linear Mermaid graphs present in the supplied readings.
// Fail closed if a new source introduces branching or unsupported syntax.
const escape = value => value.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

function parseFlow(source) {
  const lines = source.trim().split('\n');
  if (!/^flowchart LR\s*$/.test(lines.shift().trim())) throw new Error('Unsupported flowchart direction');
  const nodes = new Map(), edges = [];
  for (const raw of lines) {
    const line = raw.trim();
    if (!line) continue;
    const match = line.match(/^(\w+)(?:\["([\s\S]*?)"\])?\s*-->\s*(\w+)(?:\["([\s\S]*?)"\])?$/);
    if (!match) throw new Error('Unsupported flowchart line: ' + line);
    const [,from,fromLabel,to,toLabel] = match;
    for (const [id,label] of [[from,fromLabel],[to,toLabel]]) {
      if (label !== undefined) {
        if (nodes.has(id) && nodes.get(id) !== label) throw new Error('Conflicting node label: ' + id);
        nodes.set(id,label);
      }
    }
    edges.push([from,to]);
  }
  for (const [from,to] of edges) if (!nodes.has(from) || !nodes.has(to)) throw new Error('Missing node definition');
  const starts = [...nodes.keys()].filter(id => !edges.some(e => e[1] === id));
  const chains = starts.map(start => {
    const chain = [start];
    let current = start;
    while (true) {
      const next = edges.filter(e => e[0] === current);
      if (next.length > 1) throw new Error('Branching graph requires a new renderer');
      if (!next.length) break;
      current = next[0][1];
      if (chain.includes(current)) throw new Error('Cyclic graph requires a new renderer');
      chain.push(current);
    }
    return chain;
  });
  if (new Set(chains.flat()).size !== nodes.size || chains.flat().length !== nodes.size) throw new Error('Graph nodes were dropped or duplicated');
  if (chains.reduce((count,chain) => count + chain.length - 1,0) !== edges.length) throw new Error('Graph edges were dropped');
  return {nodes,edges,chains};
}

const designs = {
  'S01_L01:0': {variant:'competency-bridge', title:'Từ khoảng cách năng lực đến bằng chứng nghề nghiệp', tag:'CHẨN ĐOÁN NĂNG LỰC'},
  'S01_L02:0': {variant:'goal-staircase', title:'Xây mục tiêu rõ ràng, đi từ gốc đến ngọn', tag:'THIẾT KẾ LỘ TRÌNH'},
  'S02_L01:0': {variant:'recall-notebook', title:'Gấp sách lại: bạn có tự diễn giải được không?', tag:'HỌC CHỦ ĐỘNG'},
  'S02_L02:0': {variant:'practice-target', title:'Đưa điểm yếu vào tâm điểm luyện tập', tag:'LUYỆN TẬP CÓ CHỦ ĐÍCH'},
  'S02_L02:1': {variant:'six-step-route', title:'Sáu bước từ mục tiêu đến vận dụng', tag:'QUY TRÌNH TỰ HỌC'},
  'S03_L01:0': {variant:'product-workshop', title:'Đưa kiến thức qua xưởng thực hành', tag:'HỌC ĐỂ TẠO SẢN PHẨM'},
  'S03_L01:1': {variant:'evidence-pipeline', title:'Mỗi chặng tiến gần hơn đến năng lực thực tế', tag:'MẠCH HỌC QUA THỰC HÀNH'},
  'S03_L02:0': {variant:'ai-checkpoints', title:'Giữ tư duy của bạn ở cả hai đầu quy trình AI', tag:'PHẢN HỒI VÀ KIỂM CHỨNG'},
  'S04_L01:0': {variant:'knowledge-cabinet', title:'Biến kho tài liệu thành hệ thống có thể sử dụng', tag:'HỆ THỐNG TRI THỨC CÁ NHÂN'},
  'S04_L02:0': {variant:'ninety-day-calendar', title:'Một quý phát triển, ba lần nghiệm thu', tag:'KẾ HOẠCH 90 NGÀY'}
};

function renderFlow(source, {sourceFile,diagramIndex} = {}) {
  const key = sourceFile?.match(/S\d{2}_L\d{2}/)?.[0] + ':' + diagramIndex;
  const design = designs[key];
  if (!design) throw new Error('A content-specific visual design is required for ' + key);
  const {nodes,edges} = parseFlow(source);
  const node = (id,extra='') => {
    if (!nodes.has(id)) throw new Error('Missing visual node '+id);
    const [heading,...parts] = nodes.get(id).split(/<br\s*\/?\s*>/i);
    return `<div class="viz-node ${extra}" data-flow-node="${id}"><div class="flow-source-copy"><strong>${escape(heading)}</strong>${parts.length?`<p>${parts.map(escape).join('<br>')}</p>`:''}</div></div>`;
  };
  const arrow = (from,to,extra='') => `<span class="viz-arrow ${extra}" data-flow-edge="${from} ${to}" role="img" aria-label="Dẫn đến"><svg viewBox="0 0 40 24" aria-hidden="true"><path d="M2 12h33M27 4l8 8-8 8"/></svg></span>`;
  const cue = (text,extra='') => `<span class="viz-cue ${extra}">${text}</span>`;
  const warning = (extra='') => `<div class="viz-obstacle ${extra}">${node('A')}${arrow('A','B')}${node('B')}</div>`;
  const marker = (letter,title) => `<div class="viz-marker"><b>${letter}</b><span>${title}</span></div>`;
  let body;
  switch (design.variant) {
    case 'competency-bridge':
      body = `<div class="bridge-top"><div>${cue('Điểm xuất phát')}${node('A')}</div>${arrow('A','B')}<div>${cue('Bài kiểm tra thực tế')}${node('B')}</div></div>
      <div class="bridge-span"><div class="bridge-pier">${marker('A','THÁI ĐỘ')}${marker('S','KỸ NĂNG')}${marker('K','KIẾN THỨC')}</div><div class="bridge-gap">${node('C')}${cue('Xác định phần cần bồi đắp','bridge-distance')}</div></div>
      <div class="bridge-crossing">${arrow('C','D')}${node('D')}${arrow('D','E')}${node('E')}</div>`;
      break;
    case 'goal-staircase':
      body = `${warning('goal-detour')}<div class="goal-steps"><div class="goal-step step-one">${cue('01 · ĐẶT MỤC TIÊU')}${node('C')}<div class="goal-formula">${cue('Kết quả')}${cue('+')}${cue('Tiêu chuẩn')}${cue('+')}${cue('Thời hạn')}</div></div>${arrow('C','D','goal-arrow-one')}<div class="goal-step step-two">${cue('02 · XẾP THỨ TỰ HỌC')}${node('D')}<div class="goal-layers"><span>Công cụ</span><span>Kỹ năng cốt lõi</span><span>Nền tảng</span></div></div>${arrow('D','E','goal-arrow-two')}<div class="goal-step step-three">${cue('03 · HOÀN THÀNH CỘT MỐC')}${node('E')}</div></div>`;
      break;
    case 'recall-notebook':
      body = `<div class="recall-spread"><section class="recall-page recall-passive">${cue('Trang mở · Thấy quen')}${node('A')}${arrow('A','B','arrow-down')}${node('B')}<div class="recall-lines" aria-hidden="true"></div></section><section class="recall-page recall-active">${cue('Trang khép · Tự nhớ lại')}<div class="recall-tab">?</div>${node('C')}${arrow('C','D','arrow-down')}${node('D')}${arrow('D','E','arrow-down')}${node('E')}</section></div>`;
      break;
    case 'practice-target':
      body = `<div class="practice-stall">${cue('Vùng an toàn')}${warning()}</div><div class="practice-focus"><div class="practice-bullseye" aria-hidden="true"><svg viewBox="0 0 180 180"><circle cx="90" cy="90" r="78"/><circle cx="90" cy="90" r="52"/><circle cx="90" cy="90" r="26"/><path d="M90 9v34M9 90h34M90 137v34M137 90h34M90 90l60-60m-17 0h17v17"/></svg></div><div>${cue('Tập trung vào phần chưa làm được')}${node('C')}</div></div><div class="practice-leverage">${arrow('C','D','arrow-down')}${node('D')}${arrow('D','E','arrow-down')}${node('E')}</div>`;
      break;
    case 'six-step-route':
      body = `<div class="self-study-route">${[1,2,3,4,5,6].map((n)=>`<div class="route-stop route-stop-${n}"><span class="route-pin">${String(n).padStart(2,'0')}</span>${node('B'+n)}${n<6?arrow('B'+n,'B'+(n+1),'route-arrow'):''}</div>`).join('')}</div>`;
      break;
    case 'product-workshop':
      body = `<div class="workshop-inventory">${cue('Tích lũy khóa học chưa tạo ra bằng chứng')}${warning()}</div><div class="workshop-line"><div class="workshop-input">${cue('ĐẦU VÀO')}${node('C')}</div>${arrow('C','D')}<div class="workshop-machine">${cue('XỬ LÝ THỰC TẾ')}${node('D')}</div>${arrow('D','E')}<div class="workshop-document">${cue('ĐẦU RA')}${node('E')}<span class="workshop-stamp">BẰNG CHỨNG<br>NĂNG LỰC</span></div></div>`;
      break;
    case 'evidence-pipeline':
      body = `<div class="evidence-pipeline">${[1,2,3,4,5].map(n=>`<div class="evidence-stage"><div class="evidence-gate"><span>${n}</span>${n<5?arrow('S'+n,'S'+(n+1)):''}</div>${node('S'+n)}</div>`).join('')}</div><p class="viz-caption">Từ hiểu nguyên lý đến chỉnh sửa phiên bản mới: mỗi mũi tên là một hành động thực tế.</p>`;
      break;
    case 'ai-checkpoints':
      body = `${warning('ai-shortcut')}<div class="ai-human-control"><div class="ai-gates"><div>${marker('1','TỰ NGHĨ')}</div><span>→</span><div>${marker('2','AI HỖ TRỢ')}</div><span>→</span><div>${marker('3','TỰ KIỂM CHỨNG')}</div></div>${node('C')}</div>${arrow('C','D','arrow-down')}<div class="ai-feedback"><div class="ai-feedback-wheel" aria-label="Vòng lặp cải thiện 5 bước"><span>Thực hiện</span><span>Nhận phản hồi</span><span>Phân tích nguyên nhân</span><span>Điều chỉnh</span><span>Thử lại</span><b>CẢI<br>TIẾN</b><svg viewBox="0 0 280 280" aria-hidden="true"><path d="M140 27A113 113 0 1 1 30 112M21 122l9-10 13 5"/></svg></div><div>${node('D')}${arrow('D','E','arrow-down')}${node('E')}</div></div>`;
      break;
    case 'knowledge-cabinet':
      body = `<div class="pkm-entry">${warning()}</div><div class="pkm-system"><div class="pkm-map">${cue('ĐỊNH HƯỚNG')}${node('C')}${arrow('C','D','arrow-down')}</div><div class="pkm-folder"><span class="pkm-folder-tab">PKM · KHO TRI THỨC</span>${node('D')}<div class="pkm-drawers">${['01 · Dự án đang triển khai','02 · Năng lực cốt lõi','03 · Tài nguyên tham khảo','04 · Lưu trữ'].map(t=>`<div><span class="drawer-handle" aria-hidden="true"></span>${t}</div>`).join('')}</div></div><div class="pkm-reuse">${arrow('D','E','arrow-down')}${node('E')}</div></div>`;
      break;
    case 'ninety-day-calendar':
      body = `${warning('calendar-old-plan')}<div class="calendar-blueprint">${cue('BẢN THIẾT KẾ HÀNH ĐỘNG')}${node('C')}<div class="calendar-components">${['Khoảng cách','Mục tiêu','Phương pháp','Tài nguyên','Sản phẩm','Thời gian'].map((t,i)=>`<span><b>0${i+1}</b>${t}</span>`).join('')}</div></div>${arrow('C','D','arrow-down')}<div class="calendar-quarter"><div class="calendar-ruler"><span>NGÀY 01</span><span>NGÀY 30</span><span>NGÀY 60</span><span>NGÀY 90</span></div><div class="calendar-months"><div><b>01—30</b><strong>Nền tảng</strong><span>Kiến thức & thói quen</span></div><div><b>31—60</b><strong>Luyện tập</strong><span>Bài toán & bản nháp</span></div><div><b>61—90</b><strong>Hoàn thiện</strong><span>Phản hồi & đóng gói</span></div></div>${node('D')}</div><div class="calendar-finish">${arrow('D','E','arrow-down')}${node('E')}${cue('90 NGÀY · NGHIỆM THU BẰNG SẢN PHẨM')}</div>`;
      break;
    default: throw new Error('No template for '+design.variant);
  }
  for (const [id] of nodes) if (!body.includes(`data-flow-node="${id}"`)) throw new Error('Visual dropped node '+id);
  for (const [from,to] of edges) if (!body.includes(`data-flow-edge="${from} ${to}"`)) throw new Error('Visual dropped edge '+from+' '+to);
  return `<figure class="lesson-flow skl-visual ${design.variant}" data-visual-design="${design.variant}" data-flow-source="${escape(source)}" data-flow-edges="${escape(JSON.stringify(edges))}"><figcaption><span>${design.tag}</span><strong>${design.title}</strong></figcaption>${body}</figure>`;
}
module.exports = {parseFlow, renderFlow, designs};
