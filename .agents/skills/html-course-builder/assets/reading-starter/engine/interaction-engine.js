(function(){
 'use strict';
 const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const norm=v=>String(v??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase().replace(/[^a-z0-9\s]/g,' ').replace(/\s+/g,' ').trim();
 const names={flashcards:'Thẻ ôn tập',cloze:'Điền từ còn thiếu',sorting:'Phân loại',matching:'Ghép cặp',branch:'Xử lý tình huống',experiment:'Thay đổi số liệu',hotspots:'Tìm hiểu từng thành phần',contrast:'So sánh phương án',errorhunt:'Tìm lỗi',timeline:'Sắp xếp các bước',rewrite:'Chỉnh sửa nội dung',builder:'Điền thông tin',redact:'Biên tập dữ liệu',budget:'Phân bổ lượt thử',calculation:'Tính toán'};
 const btn=(action,text,attrs='',cls='')=>`<button type="button" class="dv-button ${cls}" data-dv-action="${action}" ${attrs}>${text}</button>`;
 function sentence(config,values=[],attrs=i=>`data-dv-blank="${i}"`){
  return config.sentence.split(/(\[\[\d+\]\])/g).map(part=>{const m=part.match(/^\[\[(\d+)\]\]$/);return m?`<label class="dv-blank"><span class="dv-sr">Ô trống ${Number(m[1])+1}</span><input type="text" autocomplete="off" autocapitalize="off" spellcheck="false" ${attrs(Number(m[1]))} value="${esc(values[Number(m[1])]||'')}" aria-label="Ô trống ${Number(m[1])+1}" placeholder="${Number(m[1])+1}"></label>`:esc(part);}).join('');
 }
 function gradeBlanks(config,values=[]){return config.blanks.map((b,i)=>({ok:[b.answer,...(b.aliases||[])].some(v=>norm(v)===norm(values[i])),answer:b.answer,value:values[i]||''}));}

 // Thanh trượt lấy khoảng giá trị và kết quả theo từng khoảng từ cấu hình của bài.
 function experimentRange(c){return c.range;}
 function experimentOutput(c,s){const r=c.bands.find(b=>Number(s.value)<=b.max)||c.bands[c.bands.length-1];return `<div class="dv-stat"><span>${esc(c.outputLabel||'Kết quả quan sát')}</span><strong>${esc(r.label)}</strong></div><p class="dv-observation">${esc(r.text)}</p>`;}
 function summary(c,s){
  if(!s.result)return '<p class="dv-legacy">Bạn đã mở phần nguồn ở lượt học trước. Có thể thử tương tác mới để nhìn khái niệm từ một góc khác.</p>';
  let body='';
  if(s.result.helped)return '<p>Chọn Thử lại để tự làm; hoặc mở Hướng dẫn để xem cách làm tham khảo.</p>';

  if(c.type==='calculation')body=`<ul>${c.fields.map((f,i)=>`<li><strong>${Math.abs(Number(s.values[i])-f.answer)<=f.tolerance?'Khớp kết quả':'Cần tính lại'}</strong> · ${esc(f.label)}: bạn nhập ${esc(s.values[i])}; đối chiếu ${f.answer.toLocaleString('vi-VN')} ${esc(f.unit)}.</li>`).join('')}</ul><p>${esc(c.why)}</p>`;
  if(c.type==='rewrite')body=`<p><strong>Bản sửa của bạn:</strong></p><blockquote>${esc(s.text||c.initial)}</blockquote><p><strong>Đối chiếu:</strong> ${esc(c.model)}</p><ul>${c.checks.map(t=>'<li>'+esc(t)+'</li>').join('')}</ul><p>Tự đối chiếu, không chấm đúng tự động.</p>`;
  if(c.type==='builder')body=`<ul>${c.fields.map((f,i)=>'<li><strong>'+esc(f.label)+':</strong> '+esc(s.values[i]||'Chưa ghi')+'</li>').join('')}</ul><p>${esc(c.model)}</p><p>Đủ trường ghi nhận đã thử; nội dung cần tự rà và kiểm thử.</p>`;
  if(c.type==='redact')body=`<ul>${c.segments.map((r,i)=>'<li><strong>'+(Boolean(s.marks[i])===r.sensitive?'Phù hợp':'Cần xem lại')+'</strong> · '+esc(r.text)+' — '+esc(r.why)+'</li>').join('')}</ul><p>Dữ liệu giả định. Đối chiếu theo bài tập, không chứng nhận đã ẩn danh đầy đủ.</p>`;
  if(c.type==='budget')body=`<ul>${c.groups.map((g,i)=>'<li>'+esc(g)+': '+(s.values[i]||0)+' lượt</li>').join('')}</ul><p>${c.groups.some((_,i)=>!s.values[i])?'Còn nhóm chưa có lượt.':'Mọi nhóm đều đã có lượt.'} ${esc(c.why)}</p>`;
  if(c.type==='flashcards')body=`<p>Đã tự nghĩ và lật ${c.cards.length} thẻ. Việc lật thẻ ghi nhận bạn đã xem, không tự chứng nhận đã nhớ.</p>`;
  if(c.type==='hotspots')body=`<p>Đã khám phá ${c.parts.length} điểm trong sơ đồ khái niệm. Bây giờ ghép các ý với phần giải thích đầy đủ.</p>`;
  if(c.type==='cloze'){const rows=gradeBlanks(c,s.values);body=`<p>${rows.filter(r=>r.ok).length}/${rows.length} cụm từ khớp gợi ý. Chấp nhận cách viết hoa/thường và có hoặc không dấu trong các biến thể đã khai báo.</p><ul>${rows.map((r,i)=>`<li><strong>${r.ok?'Khớp gợi ý':'Đối chiếu ô '+(i+1)}</strong>: ${esc(r.answer)}${r.ok?'':'. Bạn đã điền: '+esc(r.value)}</li>`).join('')}</ul><p>${esc(c.why)}</p>`;}
  if(c.type==='sorting')body=`<ul>${c.items.map((r,i)=>`<li><strong>${Number(s.assignments[i])===r.answer?'Ghép phù hợp':'Cần xem lại'}</strong> · ${esc(r.text)} → ${esc(c.categories[r.answer])}. ${esc(r.why)}</li>`).join('')}</ul>`;
  if(c.type==='matching')body=`<ul>${c.left.map((l,i)=>`<li><strong>${s.pairs[i]===i?'Đúng':'Chưa đúng'}</strong> · ${esc(l)}<br>Bạn nối: ${esc(c.right[s.pairs[i]]||'Chưa nối')}${s.pairs[i]===i?'':`<br>Đối chiếu: ${esc(c.right[i])}`}. ${esc(c.why[i])}</li>`).join('')}</ul>`;
  if(c.type==='contrast')body=`<p>Bạn chọn ${esc(s.choice===0?c.left.label:c.right.label)}. ${s.choice===c.answer?'Lựa chọn khớp tiêu chí đang xét.':'Hãy đối chiếu lại tiêu chí thay vì chỉ nhìn câu nào hấp dẫn hơn.'}</p><p>${esc(c.why)}</p>`;
  if(c.type==='errorhunt')body=`<ul>${c.statements.map((r,i)=>`<li><strong>${r.error?'Cần phản biện':'Có cơ sở trong bài'}</strong> · ${esc(r.text)}<br>${esc(r.why)}<br><strong>${Boolean(s.marks[i])===r.error?'Đúng cách đánh dấu.':'Chưa đúng cách đánh dấu.'}</strong></li>`).join('')}</ul>`;
  if(c.type==='timeline'){
   const order=s.order||c.initial,correct=order.filter((n,i)=>n===i).length;
   body=`<p><strong>${correct===c.steps.length?'Đúng toàn bộ trình tự.':'Cần sửa trình tự.'}</strong> ${correct}/${c.steps.length} vị trí đúng.</p><ol class="dv-order-feedback">${order.map((n,i)=>`<li class="${n===i?'is-correct':'is-incorrect'}"><strong>Vị trí ${i+1} · ${n===i?'Đúng':'Sai'}</strong><span>Bạn xếp: ${esc(c.steps[n])}</span>${n===i?'':`<span>Cần là: ${esc(c.steps[i])}</span>`}</li>`).join('')}</ol><p><strong>Trình tự đúng:</strong> ${c.steps.map(esc).join(' → ')}.</p><p>${esc(c.why)}</p>`;
  }
  if(c.type==='experiment')body=`<p>${s.prediction===c.answer?'Dự đoán khớp giả định mô phỏng.':'Dự đoán cần đối chiếu với kết quả quan sát trong mô hình.'}</p><p>${esc(c.why)}</p><p>Giá trị cuối bạn thử: ${esc(s.value)}${experimentRange(c).unit}.</p>`;
  if(c.type==='branch'){const route=c.paths[s.path[0]],end=route.choices[s.path[1]];body=`<p><strong>Đường bạn đã thử:</strong> ${esc(route.label)} → ${esc(end.label)}.</p><p>${esc(route.outcome)}</p><p>${esc(end.outcome)}</p><p>Đây là tình huống luyện tập và phản hồi theo nguyên tắc, không phải dự báo kết quả kinh doanh thật.</p>`;}
  return `<div class="dv-feedback-content"><p class="dv-format">${esc(names[c.type])} · nhận xét</p>${body}</div>`;
 }
 function create({config:c,prefix,read,save,complete}){
  const el=document.createElement('div');el.className='dv-engine dv-'+c.type;el.dataset.discoveryType=c.type;
  function state(){const s=read();for(const k of ['values','seen','flipped','assignments','pairs','marks','path'])if(!Array.isArray(s[k]))s[k]=[];if(c.type==='budget')s.values=c.groups.map((_,i)=>Number.isInteger(s.values[i])?s.values[i]:0);if(c.type==='timeline'&&(!Array.isArray(s.order)||s.order.length!==c.steps.length))s.order=[...c.initial];if(c.type==='experiment'&&!Number.isFinite(s.value))s.value=experimentRange(c).value;return s;}
  function ready(s){switch(c.type){case'calculation':return c.fields.every((_,i)=>String(s.values[i]??'').trim()!==''&&Number.isFinite(Number(s.values[i])));case'rewrite':return String(s.text||'').trim().length>=12&&norm(s.text)!==norm(c.initial);case'builder':return c.fields.every((_,i)=>String(s.values[i]||'').trim().length>=5);case'redact':return s.marks.some(Boolean);case'budget':return s.values.reduce((n,v)=>n+v,0)===c.total;case'flashcards':return c.cards.every((_,i)=>s.seen[i]);case'cloze':return c.blanks.every((_,i)=>String(s.values[i]||'').trim());case'sorting':return c.items.every((_,i)=>Number.isInteger(s.assignments[i]));case'matching':return c.left.every((_,i)=>Number.isInteger(s.pairs[i]));case'contrast':return Number.isInteger(s.choice);case'errorhunt':return s.marks.some(Boolean);case'timeline':return true;case'experiment':return Number.isInteger(s.prediction)&&s.moved;case'hotspots':return c.parts.every((_,i)=>s.seen[i]);case'branch':return s.path.length===2;default:return false;}}

  function missing(s){
   if(c.type==='calculation')return 'Điền đủ các kết quả bằng số, không gõ đơn vị hoặc dấu phân cách hàng nghìn.';
   if(c.type==='rewrite')return 'Hãy chỉnh sửa bản nháp trước khi xem nhận xét.';
   if(c.type==='builder')return 'Thử ghi đủ các phần của bản thiết kế. Mỗi phần cần một ý cụ thể.';
   if(c.type==='budget')return 'Còn '+(c.total-s.values.reduce((n,v)=>n+v,0))+' lượt chưa phân bổ. Dùng nút + hoặc − để điều chỉnh.';
   if(c.type==='redact')return 'Thử chọn ít nhất một đoạn bạn muốn loại khỏi bản gửi.';
   if(c.type==='sorting')return 'Còn thẻ chưa được xếp. Chọn thẻ rồi chọn nhóm.';
   if(c.type==='matching')return 'Nối đủ các ý: chọn bên trái trước, rồi chọn bên phải.';
   if(c.type==='cloze')return 'Hãy điền thử tất cả ô trống; có thể gõ không dấu.';
   if(c.type==='flashcards')return 'Tự nghĩ và lật đủ các thẻ trước khi nối với bài đọc.';
   if(c.type==='hotspots')return 'Còn thành phần chưa được mở. Bấm từng mục để xem đủ thông tin.';
   if(c.type==='branch')return s.path.length?'Còn quyết định tiếp theo trong nhánh bạn đang thử.':'Chọn một hướng để xem bối cảnh và câu hỏi tiếp theo.';
   if(c.type==='contrast')return 'Thử chọn một phương án theo tiêu chí đang xét.';
   if(c.type==='errorhunt')return 'Đánh dấu ít nhất một phát biểu bạn muốn phản biện.';
   if(c.type==='experiment')return 'Chọn dự đoán, rồi thay thanh trượt để quan sát.';
   return 'Hãy làm bài hoặc xem hướng dẫn trước khi tiếp tục.';
  }
  function work(s){
   if(c.type==='calculation')return `<p class="dv-instruction">Dữ liệu giả định. Tính trước khi đối chiếu; nhập số không có dấu phân cách hàng nghìn.</p><div class="dv-builder">${c.fields.map((f,i)=>`<label><strong>${esc(f.label)} (${esc(f.unit)})</strong><input type="number" step="any" data-dv-blank="${i}" value="${esc(s.values[i]??'')}"></label>`).join('')}</div>`;
   if(c.type==='rewrite')return `<p class="dv-instruction">Sửa bản nháp, rồi lưu để xem mẫu và tự đối chiếu.</p><label class="dv-editor-label" for="${prefix}-rewrite">Bản đang sửa</label><textarea id="${prefix}-rewrite" data-dv-rewrite rows="5">${esc(s.text??c.initial)}</textarea><p class="dv-small">Chỉ kiểm đã sửa, không tự chấm nội dung đúng.</p>`;
   if(c.type==='builder')return `<p class="dv-instruction">Điền các thông tin dưới đây, sau đó xem nhận xét để kiểm tra bản nháp.</p><div class="dv-builder">${c.fields.map((f,i)=>`<label for="${prefix}-field-${i}"><strong>${esc(f.label)}</strong><textarea id="${prefix}-field-${i}" data-dv-blank="${i}" rows="2" placeholder="${esc(f.placeholder)}">${esc(s.values[i]||'')}</textarea></label>`).join('')}</div>`;
   if(c.type==='redact')return `<p class="dv-instruction">Dữ liệu giả định. Bấm đoạn cần loại; bấm lại để giữ. Giữ đủ thông tin để phân loại.</p><div class="dv-redact-rack">${c.segments.map((r,i)=>btn('redact',`<span>${esc(r.text)}</span><small>${s.marks[i]?'Đã loại khỏi bản gửi':'Đang giữ'}</small>`,`data-index="${i}" aria-pressed="${!!s.marks[i]}"`,s.marks[i]?'is-redacted':'')).join('')}</div><div class="dv-clean-preview" role="status"><strong>Bản gửi tạm:</strong><p>${c.segments.map((r,i)=>s.marks[i]?'[ĐÃ_LOẠI]':esc(r.text)).join(' · ')}</p></div>`;
   if(c.type==='budget'){const used=s.values.reduce((n,v)=>n+v,0);return `<p class="dv-instruction">Phân bổ ${c.total} lượt thử. Không có tỷ lệ đúng cho mọi hệ thống; xem lựa chọn bao phủ điều gì.</p><div class="dv-budget-total" role="status">Đã dùng <strong>${used}/${c.total}</strong> · Còn ${c.total-used}</div><div class="dv-budget-grid">${c.groups.map((g,i)=>`<section><strong>${esc(g)}</strong><div>${btn('budget-minus','−',`data-index="${i}" aria-label="Giảm ${esc(g)}" ${!s.values[i]?'disabled':''}`,'dv-quiet')}<output>${s.values[i]}</output>${btn('budget-plus','+',`data-index="${i}" aria-label="Tăng ${esc(g)}" ${used>=c.total?'disabled':''}`,'dv-quiet')}</div></section>`).join('')}</div>`;}
   if(c.type==='flashcards')return `<p class="dv-instruction">Tự trả lời trong đầu, rồi lật từng thẻ. Có thể lật về mặt câu hỏi để thử nhớ lại.</p><div class="dv-flash-grid">${c.cards.map((card,i)=>`<button type="button" class="dv-flash ${s.flipped[i]?'is-back':''}" data-dv-action="flip" data-index="${i}" aria-label="Thẻ ${i+1}: ${esc(card.front)}" aria-pressed="${!!s.flipped[i]}"><span class="dv-card-number">${i+1} / ${c.cards.length}</span><strong ${s.flipped[i]?'hidden':''}>${esc(card.front)}</strong><span class="dv-card-answer" ${s.flipped[i]?'':'hidden'}>${esc(card.back)}</span><small>${s.flipped[i]?'Lật về câu hỏi':'Tự nhớ rồi lật thẻ'}</small></button>`).join('')}</div><p class="dv-progress">Đã xem ${c.cards.filter((_,i)=>s.seen[i]).length}/${c.cards.length} thẻ</p>`;
   if(c.type==='cloze')return `<p class="dv-instruction">Gọi lại cụm từ trước khi đối chiếu. Có thể gõ có hoặc không dấu.</p><div class="dv-sentence">${sentence(c,s.values)}</div>`;
   if(c.type==='sorting')return `<p class="dv-instruction">Chọn một thẻ, rồi chọn nơi đặt thẻ. Các nút dùng được bằng bàn phím; không cần kéo thả.</p><div class="dv-rack">${c.items.map((r,i)=>Number.isInteger(s.assignments[i])?'':btn('card',esc(r.text),`data-index="${i}" aria-pressed="${s.selected===i}"`,s.selected===i?'is-picked':'')).join('')||'<p>Tất cả thẻ đã được xếp. Có thể gỡ một thẻ để đổi nhóm.</p>'}</div><div class="dv-bins">${c.categories.map((cat,i)=>`<section class="dv-bin">${btn('bin',esc(cat),`data-index="${i}"`,'dv-bin-target')}<ul>${c.items.map((r,j)=>s.assignments[j]===i?`<li><span>${esc(r.text)}</span>${btn('unbin','Gỡ',`data-index="${j}" aria-label="Gỡ ${esc(r.text)}"`,'dv-mini')}</li>`:'').join('')}</ul></section>`).join('')}</div>`;
   if(c.type==='matching')return `<p class="dv-instruction">Chọn ý bên trái rồi chọn ý bên phải. Bấm “Gỡ cặp” ở hàng bên trái để bỏ mối nối; bấm lại ý phải đã nối khi chưa chọn ý trái cũng gỡ được. Có thể đổi và nối lại trước khi kiểm tra.</p><div class="dv-pair-grid"><div class="dv-pair-column">${c.left.map((v,i)=>`<div class="dv-pair-row">${btn('left',`<b>${i+1}</b><span>${esc(v)}</span>`,`data-index="${i}" data-pair-left="${i}" aria-pressed="${s.selected===i}"`,s.selected===i?'is-picked':'')}${Number.isInteger(s.pairs[i])?btn('unpair','Gỡ cặp',`data-index="${i}" aria-label="Gỡ cặp ${i+1}: ${esc(v)}"`,'dv-mini dv-unpair'):''}</div>`).join('')}</div><div class="dv-pair-column">${c.rightOrder.map(i=>{const match=s.pairs.indexOf(i);return btn('right',`<b>${match>=0?match+1:'·'}</b><span>${esc(c.right[i])}</span>`,`data-index="${i}" data-pair-right="${i}" aria-label="${esc(c.right[i])}${match>=0?' · Đã nối cặp '+(match+1):''}"`,match>=0?'is-paired':'');}).join('')}</div><svg class="dv-pair-lines" aria-hidden="true"></svg></div>`;
   if(c.type==='contrast')return `<p class="dv-instruction">Đọc hai phương án và chọn phương án khớp câu hỏi đang xét. Lý do được mở sau lượt dự đoán.</p><div class="dv-contrast-grid">${[c.left,c.right].map((x,i)=>`<button type="button" class="dv-compare ${s.choice===i?'is-picked':''}" data-dv-action="choose" data-index="${i}" aria-pressed="${s.choice===i}"><span class="dv-format">${esc(x.label)}</span><strong>${esc(x.text)}</strong><small>${s.choice===i?'Đang chọn':'Chọn phương án này'}</small></button>`).join('')}</div>`;
   if(c.type==='errorhunt')return `<p class="dv-instruction">Đánh dấu phát biểu cần phản biện. Bạn có thể chọn nhiều câu; chưa xem lý do vội.</p><div class="dv-clues">${c.statements.map((r,i)=>btn('mark',`<span class="dv-clue-index">${s.marks[i]?'!':i+1}</span><span>${esc(r.text)}</span>`,`data-index="${i}" aria-pressed="${!!s.marks[i]}"`,s.marks[i]?'is-suspect':'')).join('')}</div>`;
   if(c.type==='timeline')return `<p class="dv-instruction">Dùng nút lên/xuống để dựng trình tự. Sau đó kiểm tra mối nối giữa các bước.</p><ol class="dv-timeline">${s.order.map((n,i)=>`<li><span class="dv-step-index">${i+1}</span><strong>${esc(c.steps[n])}</strong><span>${btn('move','Lên',`data-index="${i}" data-delta="-1" ${i===0?'disabled':''}`,'dv-mini')}${btn('move','Xuống',`data-index="${i}" data-delta="1" ${i===s.order.length-1?'disabled':''}`,'dv-mini')}</span></li>`).join('')}</ol>`;
   if(c.type==='experiment'){const range=experimentRange(c);return `<p class="dv-instruction">Mô hình luyện tập với giả định cố định. Chọn dự đoán, rồi thay đổi biến để quan sát.</p><p class="dv-prediction">${esc(c.prediction)}</p><div class="dv-experiment-choices">${c.options.map((o,i)=>btn('predict',esc(o),`data-index="${i}" aria-pressed="${s.prediction===i}"`,s.prediction===i?'is-picked':'')).join('')}</div><label class="dv-range-label" for="${prefix}-range">Giá trị thử: <output class="dv-slider-value" id="${prefix}-value">${esc(s.value)}${range.unit}</output></label><input type="range" id="${prefix}-range" min="${range.min}" max="${range.max}" step="${range.step}" value="${s.value}" data-dv-range aria-describedby="${prefix}-value" ${Number.isInteger(s.prediction)?'':'disabled'}><div class="dv-readout" aria-live="polite">${experimentOutput(c,s)}</div>`;}
   if(c.type==='hotspots')return `<p class="dv-instruction">Bấm vào từng thành phần để đọc giải thích. Đây là sơ đồ khái niệm, không phải ảnh chụp phần mềm.</p><div class="dv-map dv-map-${c.layout}"><div class="dv-map-top">${c.layout==='page'?'BẢN PHÁC THẢO MỘT TRANG':c.layout==='search'?'THÔNG TIN CẦN KIỂM TRA':'CÁC THÀNH PHẦN'}</div>${c.parts.map((r,i)=>btn('spot',`<span class="dv-spot-dot">${s.seen[i]?'✓':i+1}</span><strong>${esc(r.label)}</strong>`,`data-index="${i}" aria-pressed="${s.active===i}"`,s.active===i?'is-picked':'')).join('')}</div><div class="dv-spot-explanation" role="status">${Number.isInteger(s.active)?`<strong>${esc(c.parts[s.active].label)}</strong><p>${esc(c.parts[s.active].description)}</p>`:'Bấm vào một thành phần để xem vai trò của nó.'}</div><p class="dv-progress">Đã xem ${c.parts.filter((_,i)=>s.seen[i]).length}/${c.parts.length} thành phần</p>`;
   if(c.type==='branch'){const first=s.path[0],route=c.paths[first];return `<p class="dv-instruction">Tình huống luyện tập. Quyết định đầu tiên sẽ thay đổi bối cảnh và câu hỏi tiếp theo.</p><p class="dv-branch-context">${esc(c.context)}</p><div class="dv-branch-choices">${c.paths.map((r,i)=>btn('route',esc(r.label),`data-index="${i}" aria-pressed="${first===i}"`,first===i?'is-picked':'')).join('')}</div>${route?`<div class="dv-branch-next"><p class="dv-format">Sau quyết định của bạn</p><p>${esc(route.outcome)}</p><strong>${esc(route.question)}</strong><div class="dv-branch-choices">${route.choices.map((r,i)=>btn('follow',esc(r.label),`data-index="${i}" aria-pressed="${s.path[1]===i}"`,s.path[1]===i?'is-picked':'')).join('')}</div>${Number.isInteger(s.path[1])?`<p class="dv-branch-outcome" role="status">${esc(route.choices[s.path[1]].outcome)}</p>`:''}</div>`:''}`;}
   return '';
  }
  function review(s){
   if(!s.result)return '';
   const g=RCActivitySupport.grade(c,s),self=g.kind!=='objective';
   return `<section class="dv-review" id="${prefix}-review" tabindex="-1" aria-label="Kết quả hoạt động"><h5>Kết quả đối chiếu</h5>${RCActivitySupport.verdict(c,s)}${summary(c,s)}${RCActivitySupport.criteria(c)}${self?`<div class="dv-self-actions" aria-label="Tự đánh giá">${btn('self-ok','Tôi đã đáp ứng tiêu chí','','dv-quiet')}${btn('self-revise','Tôi cần sửa thêm','','dv-quiet')}</div><p class="dv-self-note">${s.selfAssessment==='ok'?'Bạn tự đánh giá đã đáp ứng tiêu chí.':s.selfAssessment==='revise'?'Bạn tự đánh giá cần sửa thêm. Hãy thử lại và kiểm từng tiêu chí.':'Đây là tự đánh giá của bạn, không phải chấm đúng/sai tự động.'}</p>`:''}${btn('retry','Thử lại','','dv-quiet')}</section>`;
  }
  function render(focus){const s=state();el.innerHTML=`<p class="dv-format">${esc(names[c.type])}</p><h4 class="dv-title">${esc(c.title)}</h4>${c.question?`<p class="dv-leading-question">${esc(c.question)}</p>`:""}${work(s)}<p class="dv-message" role="status">${esc(s.error||'')}</p><div class="dv-actions">${btn('check',c.submitLabel||(['flashcards','hotspots'].includes(c.type)?'Ghi nhận và đối chiếu':'Kiểm tra câu trả lời'))}${btn('hint',s.hint?'Ẩn gợi ý':c.hintLabel||'Gợi ý',`aria-expanded="${!!s.hint}" aria-controls="${prefix}-hint"`,'dv-quiet')}${btn('help',s.helpOpen?'Ẩn hướng dẫn':c.helpLabel||'Hướng dẫn',`aria-expanded="${!!s.helpOpen}" aria-controls="${prefix}-help"`,'dv-quiet')}</div><p id="${prefix}-hint" class="dv-hint" ${s.hint?'':'hidden'}>${esc(c.hint)}</p><section id="${prefix}-help" class="dv-help" tabindex="-1" ${s.helpOpen?'':'hidden'}><h5>Hướng dẫn thực hiện</h5>${s.helpOpen?RCActivitySupport.help(c):''}</section><div class="dv-feedback-host" aria-live="polite">${review(s)}</div>`;requestAnimationFrame(drawPairs);if(focus){const target=el.querySelector(focus);target?.focus({preventScroll:true});}}

  function drawPairs(){if(c.type!=='matching'||!el.getClientRects().length)return;const grid=el.querySelector('.dv-pair-grid'),svg=el.querySelector('.dv-pair-lines');if(!grid||!svg)return;const r=grid.getBoundingClientRect();svg.setAttribute('viewBox',`0 0 ${r.width} ${r.height}`);svg.innerHTML=state().pairs.map((target,i)=>{if(!Number.isInteger(target))return '';const a=grid.querySelector(`[data-pair-left="${i}"]`).closest('.dv-pair-row').getBoundingClientRect(),b=grid.querySelector(`[data-pair-right="${target}"]`).getBoundingClientRect();const x1=a.right-r.x,y1=a.y+a.height/2-r.y,x2=b.x-r.x,y2=b.y+b.height/2-r.y;return `<path d="M${x1},${y1}C${(x1+x2)/2},${y1} ${(x1+x2)/2},${y2} ${x2},${y2}" fill="none" stroke="${['#2563eb','#059669','#7c3aed','#d97706'][i%4]}" stroke-width="2"/>`;}).join('');}
  el.addEventListener('click',event=>{const target=event.target.closest('[data-dv-action]');if(!target||target.disabled)return;const s=state(),i=Number(target.dataset.index),action=target.dataset.dvAction;s.error='';
   if(action==='redact')s.marks[i]=!s.marks[i];
   if(action==='budget-plus'&&s.values.reduce((n,v)=>n+v,0)<c.total)s.values[i]++;
   if(action==='budget-minus'&&s.values[i]>0)s.values[i]--;
   if(action==='flip'){s.flipped[i]=!s.flipped[i];s.seen[i]=true;}
   if(action==='card'||action==='left')s.selected=s.selected===i?null:i;
   if(action==='bin'){if(!Number.isInteger(s.selected)){s.error='Chọn một thẻ trước, rồi chọn nhóm muốn đặt vào.';}else{s.assignments[s.selected]=i;s.selected=null;}}
   if(action==='unbin'){s.assignments[i]=null;s.selected=i;}
   if(action==='unpair'){s.pairs[i]=null;s.selected=null;}
   if(action==='right'){const old=s.pairs.indexOf(i);if(!Number.isInteger(s.selected)){if(old>=0){s.pairs[old]=null;s.selected=null;}else s.error='Chọn một ý bên trái trước.';}else{if(old>=0)s.pairs[old]=null;s.pairs[s.selected]=i;s.selected=null;}}

   if(action==='choose')s.choice=i;
   if(action==='mark')s.marks[i]=!s.marks[i];
   if(action==='move'){const to=i+Number(target.dataset.delta);if(to>=0&&to<s.order.length)[s.order[i],s.order[to]]=[s.order[to],s.order[i]];}
   if(action==='predict')s.prediction=i;
   if(action==='spot'){s.active=i;s.seen[i]=true;}
   if(action==='route')s.path=[i];
   if(action==='follow')s.path=[s.path[0],i];
   const edits=['redact','budget-plus','budget-minus','bin','unbin','unpair','right','choose','mark','move','predict','route','follow','flip','spot'];
   if(edits.includes(action)){delete s.result;delete s.selfAssessment;el.dispatchEvent(new CustomEvent('ai-activity-edited',{bubbles:true}));}
   if(action==='hint')s.hint=!s.hint;
   if(action==='help'){s.helpOpen=!s.helpOpen;s.helpViewed=true;save();render(s.helpOpen?'.dv-help':'[data-dv-action="help"]');return;}
   if(action==='retry'){delete s.result;delete s.selfAssessment;el.dispatchEvent(new CustomEvent('ai-activity-edited',{bubbles:true}));save();render('[data-dv-action="check"]');return;}
   if(action==='self-ok'||action==='self-revise'){s.selfAssessment=action==='self-ok'?'ok':'revise';save();render('.dv-self-note');return;}
   if(action==='check'){if(!ready(s))s.error=missing(s);else{
    const answers=JSON.parse(JSON.stringify(s));delete answers.attemptHistory;delete answers.result;delete answers.error;
    s.attemptHistory=Array.isArray(s.attemptHistory)?s.attemptHistory:[];
    s.attemptHistory.push({answers,assessment:RCActivitySupport.grade(c,s),at:new Date().toISOString()});
    s.result={helped:false,helpViewed:!!s.helpViewed};save();render('.dv-review');complete();return;
   }}
   save();render(action==='move'?`[data-dv-action="move"][data-index="${Math.max(0,i+Number(target.dataset.delta))}"]:not([disabled])`:action==='unpair'?`[data-pair-left="${i}"]`:`[data-dv-action="${action}"][data-index="${i}"]`);
  });
  el.addEventListener('input',event=>{const t=event.target,s=state();if(t.hasAttribute('data-dv-rewrite'))s.text=t.value;if(t.dataset.dvBlank!==undefined)s.values[Number(t.dataset.dvBlank)]=t.value;if(t.hasAttribute('data-dv-range')){const r=experimentRange(c);s.value=Math.min(r.max,Math.max(r.min,Number(t.value)));s.moved=true;el.querySelector('.dv-slider-value').textContent=s.value+r.unit;el.querySelector('.dv-readout').innerHTML=experimentOutput(c,s);}delete s.result;delete s.selfAssessment;el.dispatchEvent(new CustomEvent('ai-activity-edited',{bubbles:true}));s.error='';const message=el.querySelector('.dv-message');if(message)message.textContent='';const feedback=el.querySelector('.dv-feedback-host');if(feedback)feedback.innerHTML='';save();});
  new ResizeObserver(()=>requestAnimationFrame(drawPairs)).observe(el);
  return {element:el,render,summary:()=>summary(c,state()),describe:()=>{
   const s=state();const lines=[`${names[c.type]} — ${c.title}`,s.result?(s.result.helped?'Đã xem hướng dẫn khi bí':'Đã thử và đối chiếu'):'Chưa đối chiếu tương tác mới'];
   if(s.result&&!s.result.helped){const g=RCActivitySupport.grade(c,s);lines.push(g.kind==='objective'?`Kết quả: ${g.correct?'Đúng':'Chưa đúng'} (${g.count}/${g.total})`:'Kết quả: tự đối chiếu theo tiêu chí');}
   if(s.selfAssessment)lines.push('Tự đánh giá: '+(s.selfAssessment==='ok'?'Đáp ứng tiêu chí':'Cần sửa thêm'));
   if(s.attemptHistory?.length)lines.push('LỊCH SỬ LƯỢT ĐỐI CHIẾU',...s.attemptHistory.map((a,i)=>`Lượt ${i+1}: ${a.assessment.kind==='objective'?(a.assessment.correct?'Đúng':'Chưa đúng')+' '+a.assessment.count+'/'+a.assessment.total:'Tự đối chiếu'} · ${a.at}\n${RCActivitySupport.answerLines(c,a.answers).join('\n')}`));
   if(c.type==='calculation')lines.push(...c.fields.map((f,i)=>f.label+': '+(s.values[i]??'Chưa ghi')+' '+f.unit));
   if(c.type==='rewrite')lines.push(s.text||c.initial);
   if(c.type==='builder')lines.push(...c.fields.map((f,i)=>f.label+': '+(s.values[i]||'Chưa ghi')));
   if(c.type==='redact')lines.push(...c.segments.map((r,i)=>(s.marks[i]?'Đã loại: ':'Giữ: ')+r.text));
   if(c.type==='budget')lines.push(...c.groups.map((g,i)=>g+': '+s.values[i]+' lượt'));
   if(c.type==='cloze')lines.push(...c.blanks.map((_,i)=>`Ô ${i+1}: ${s.values[i]||'Chưa ghi'}`));
   if(c.type==='sorting')lines.push(...c.items.map((r,i)=>r.text+' → '+(c.categories[s.assignments[i]]||'Chưa xếp')));
   if(c.type==='matching')lines.push(...c.left.map((l,i)=>l+' ↔ '+(c.right[s.pairs[i]]||'Chưa nối')));
   if(c.type==='flashcards')lines.push(...c.cards.map((r,i)=>r.front+': '+(s.seen[i]?'Đã lật':'Chưa lật')));
   if(c.type==='hotspots')lines.push(...c.parts.map((r,i)=>r.label+': '+(s.seen[i]?'Đã khám phá':'Chưa mở')));
   if(c.type==='contrast')lines.push('Đã chọn: '+([c.left,c.right][s.choice]?.text||'Chưa chọn'));
   if(c.type==='errorhunt')lines.push(...c.statements.map((r,i)=>(s.marks[i]?'Đã đánh dấu: ':'Chưa đánh dấu: ')+r.text));
   if(c.type==='timeline')lines.push(s.order.map(i=>c.steps[i]).join(' → '));
   if(c.type==='experiment')lines.push('Dự đoán: '+(c.options[s.prediction]||'Chưa chọn'),'Giá trị thử: '+s.value+experimentRange(c).unit);
   if(c.type==='branch'){const route=c.paths[s.path[0]];lines.push('Hướng thử: '+(route?.label||'Chưa chọn')+' → '+(route?.choices[s.path[1]]?.label||'Chưa chọn tiếp'));}
   return lines.join('\n');
  }};
 }
 window.RCDiscovery={create,sentence,gradeBlanks,names};
})();
