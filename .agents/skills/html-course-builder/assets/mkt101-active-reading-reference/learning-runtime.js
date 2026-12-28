(function () {
  'use strict';
  const catalogue = window.MKT101_LEARNING || {};
  const phases = ['Dự đoán', 'Khám phá', 'Thử áp dụng', 'Nhớ lại', 'Kết nối'];
  const escape = value => String(value == null ? '' : value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const button = (action, label, attrs = '', kind = '') => `<button type="button" class="gl-button ${kind}" data-gl-action="${action}" ${attrs}>${label}</button>`;
  const instances = new Map();

  function initialize(panel, design) {
    const id = panel.id.replace('panel-', '');
    const prefix = `gl-${id}`;
    const storageKey = `MKT101:active-reading:v1:${id}`;
    const prose = panel.querySelector(':scope > .prose');
    if (!prose || panel.dataset.guidedReady) return;
    const sections = [...prose.querySelectorAll(':scope > .lesson-section-card')];
    const theory = sections[1];
    const frames = [...theory.querySelectorAll(':scope > .lesson-subsection-frame')];
    if (frames.length !== design.discoveries.length) throw new Error('Learning design/source mismatch: ' + id);
    let canStore = true;
    function defaults() {
      return {stage:0, full:false, entry:{selected:null, reason:'', confidence:'chua-chac', submitted:false}, explored:frames.map(()=>false), notes:frames.map(()=>''), discovery:frames.map(()=>({})), opened:frames.map(()=>false), practice:{answers:[], values:[], order:design.practice.initial ? [...design.practice.initial] : [], smart:{}, ux:{fast:false,mobile:false,cta:false}, submitted:false, score:0, error:''}, recall:design.recall.map(()=>({text:'',values:[],shown:false,faceBack:false,hint:false,rating:'',error:''})), previousRecall:[], application:'', complete:false, guide:false};
    }
    let state = defaults();
    try {
      const raw = JSON.parse(localStorage.getItem(storageKey) || 'null');
      if (raw && typeof raw === 'object') {
        const start = defaults();
        state = {...start, ...raw, entry:{...start.entry,...raw.entry}, practice:{...start.practice,...raw.practice}};
        state.explored = start.explored.map((_,i)=>raw.explored?.[i] === true);
        state.discovery = start.discovery.map((_,i)=>raw.discovery?.[i] && typeof raw.discovery[i]==='object' ? raw.discovery[i] : {});
        state.notes = start.notes.map((_,i)=>typeof raw.notes?.[i] === 'string' ? raw.notes[i] : '');
        state.opened = start.opened.map((_,i)=>raw.opened?.[i] === true);
        state.recall = start.recall.map((r,i)=>({...r,...(raw.recall?.[i] || {})}));
        state.previousRecall = Array.isArray(raw.previousRecall) ? raw.previousRecall.slice(-3) : [];
        state.stage = Number.isInteger(raw.stage) ? Math.max(0,Math.min(4,raw.stage)) : 0;
        if (!Number.isInteger(state.entry.selected) || state.entry.selected < 0 || state.entry.selected >= design.entry.options.length) state.entry.selected = null;
        if (!Array.isArray(state.practice.answers)) state.practice.answers = [];
        if (!Array.isArray(state.practice.values)) state.practice.values = [];
        if (design.practice.initial && (!Array.isArray(state.practice.order) || [...state.practice.order].sort().join(',') !== [...design.practice.initial].sort().join(','))) state.practice.order = [...design.practice.initial];
        state.practice.smart = {...start.practice.smart,...state.practice.smart};
        state.practice.ux = {...start.practice.ux,...state.practice.ux};
      }
    } catch (_) { canStore = false; }
    let resetPending = false;
    function done() {
      return [state.entry.submitted && (state.entry.selected !== null || (design.entry.type==='text' && state.entry.reason.trim().length>=8)), state.explored.every(Boolean), state.practice.submitted, state.recall.every(r=>r.shown && ['ok','again'].includes(r.rating)), !!state.complete];
    }
    function unlocked() { const d=done(); return !d[0]?0:!d[1]?1:!d[2]?2:!d[3]?3:4; }
    function save() {
      try { localStorage.setItem(storageKey,JSON.stringify(state)); } catch (_) { canStore=false; }
      const status = panel.querySelector('.gl-storage');
      if (status) status.textContent = canStore ? 'Tiến trình và ghi chú lưu trên trình duyệt này.' : 'Trình duyệt chưa lưu được dữ liệu; hãy tải sổ tay trước khi đóng trang.';
    }
    function lightProgress() {
      const statuses=done();const count = statuses.filter(Boolean).length;
      panel.querySelectorAll('.gl-progress-count').forEach(e=>e.textContent=`${count}/5 chặng`);
      panel.querySelectorAll('progress.gl-progress').forEach(e=>e.value=count);
      panel.querySelectorAll('.gl-phases button').forEach((e,i)=>{e.disabled=i>unlocked();e.firstElementChild.textContent=statuses[i]?'✓':String(i+1).padStart(2,'0');});
    }
    const intro = document.createElement('details'); intro.className='gl-intro';
    const introSummary=document.createElement('summary');introSummary.textContent='Mục tiêu và kết nối bài học';intro.append(introSummary);
    const introBody=document.createElement('div');introBody.className='gl-intro-body';intro.append(introBody);
    [...prose.childNodes].forEach(n=>{if(n.nodeType!==1 || !n.classList.contains('lesson-section-card'))introBody.append(n);});
    prose.prepend(intro);
    const chrome=document.createElement('div');chrome.className='gl-shell';prose.before(chrome);
    const footer=document.createElement('div');footer.className='gl-footer';prose.after(footer);
    prose.classList.add('gl-source');
    const discoveries=frames.map((frame,i)=>{
      const detail=document.createElement('details');detail.className='lesson-subsection-frame gl-discovery';detail.dataset.discovery=String(i);
      const summary=document.createElement('summary');const heading=frame.querySelector(':scope > h3');
      const mark=document.createElement('span');mark.className='gl-discovery-mark';mark.textContent=String(i+1).padStart(2,'0');
      const label=document.createElement('span');label.className='gl-discovery-label';summary.append(mark,heading,label);
      const gate=document.createElement('div');gate.className='gl-discovery-gate';
      const engine=window.MKT101Discovery.create({config:design.discoveries[i],prefix:`${prefix}-d${i}`,read:()=>state.discovery[i],save,complete:()=>{state.explored[i]=true;state.opened[i]=true;render();body.setAttribute('tabindex','-1');body.focus({preventScroll:true});drawSourceConnectors(panel);}});
      gate.append(engine.element);
      const body=document.createElement('div');body.className='gl-discovery-body';
      const before=document.createElement('p');before.className='gl-before-note';body.append(before);
      const feedback=document.createElement('aside');feedback.className='dv-source-feedback';body.append(feedback);
      if(design.sourceNotes?.[i]) { const note=document.createElement('aside');note.className='gl-source-note';note.textContent=design.sourceNotes[i];body.append(note); }
      [...frame.childNodes].forEach(n=>body.append(n));
      detail.append(summary,gate,body);frame.replaceWith(detail);
      detail.addEventListener('toggle',()=>{if(!state.full){state.opened[i]=detail.open;save();}});
      return {detail,gate,body,label,before,engine,feedback};
    });
    function radios(options, name, field, selected, disabled=false) {
      return `<div class="gl-choices">${options.map((o,i)=>`<label class="gl-choice ${Number(selected)===i&&selected!==null&&selected!==''?'is-selected':''}"><input type="radio" name="${prefix}-${name}" ${field} value="${i}" ${Number(selected)===i&&selected!==null&&selected!==''?'checked':''} ${disabled?'disabled':''}><span class="gl-choice-letter" aria-hidden="true">${String.fromCharCode(65+i)}</span><span>${escape(o)}</span></label>`).join('')}</div>`;
    }
    function entryHTML() {
      return `<section class="gl-panel gl-entry"><p class="gl-kicker">01 · Dự đoán trước khi đọc</p><h4 tabindex="-1">Bạn sẽ xử lý tình huống này thế nào?</h4><p class="gl-scenario">${escape(design.situation)}</p><form data-gl-form="entry"><fieldset><legend>${escape(design.entry.prompt||design.entry.question)}</legend>${design.entry.type==='text'?'<p class="gl-small">Viết bản nháp ngắn theo cách bạn nghĩ lúc này.</p>':radios(design.entry.options,'entry','data-gl-entry="selected"',state.entry.selected)}</fieldset><label class="gl-field-label" for="${prefix}-reason">${design.entry.type==='text'?'Bản nháp đầu tiên của bạn':'Vì sao bạn chọn như vậy? <span>(không bắt buộc)</span>'}</label><textarea id="${prefix}-reason" rows="2" data-gl-entry="reason" placeholder="Điều khiến tôi nghiêng về lựa chọn này…">${escape(state.entry.reason)}</textarea><label class="gl-field-label" for="${prefix}-confidence">Mức tự tin ban đầu</label><select id="${prefix}-confidence" data-gl-entry="confidence">${[['chua-chac','Tôi chưa chắc'],['kha-chac','Tôi khá chắc'],['rat-chac','Tôi rất chắc']].map(([v,t])=>`<option value="${v}" ${state.entry.confidence===v?'selected':''}>${t}</option>`).join('')}</select><p class="gl-small">Chưa cần đúng. Lưu nhận định này để cuối bài đối chiếu xem bạn đã thay đổi cách nghĩ ra sao.</p><p class="gl-error" role="status">${escape(state.entry.error||'')}</p>${button('commit-entry',state.entry.submitted?'Giữ nhận định này · khám phá lại':'Lưu dự đoán & bắt đầu khám phá')}</form></section>`;
    }
    const selectOptions=(categories,value)=>`<option value="">Chọn cách phân loại…</option>${categories.map((c,i)=>`<option value="${i}" ${String(value)===String(i)?'selected':''}>${escape(c)}</option>`).join('')}`;
    const resultRows = rows => `<ul class="gl-result-list">${rows.map(r=>`<li class="${r.ok?'gl-correct':'gl-reconsider'}"><strong>${r.ok?'Phù hợp':'Cần xem lại'}</strong><span>${escape(r.why)}</span></li>`).join('')}</ul>`;
    function practiceResult() {
      const p=design.practice,s=state.practice;
      if(!s.submitted)return '';
      if(['classify','matrix','match'].includes(p.type))return `<p><strong>${s.score}/${p.items.length} lựa chọn phù hợp.</strong> Xem lý do, rồi thử điều chỉnh những hàng còn nhầm.</p>${resultRows(p.items.map((r,i)=>({ok:Number(s.answers[i])===r.answer,why:r.why})))}`;
      if(p.type==='sequence')return `<p><strong>${s.score}/${p.items.length} vị trí khớp cấu trúc trong bài.</strong></p><p>${escape(p.why)}</p><p class="gl-small">Đối chiếu: ${p.items.map(escape).join(' → ')}</p>`;
      if(p.type==='calculate')return resultRows(p.fields.map((r,i)=>({ok:Math.abs(Number(String(s.values[i]).replace(',','.'))-r.answer)<0.001,why:r.why})));
      if(p.type==='smart')return `<p><strong>Bạn đã điền đủ thành phần để tự đối chiếu.</strong> Đây chưa phải đánh giá tự động về tính khả thi.</p><blockquote class="gl-target-output">Đến ${escape(s.smart.deadline)}, đạt ${escape(s.smart.target)} ${escape(s.smart.metric)} trong nhóm ${escape(s.smart.audience)}.</blockquote><p><strong>Phù hợp vì:</strong> ${escape(s.smart.relevance)}</p><p><strong>Căn cứ cần kiểm chứng:</strong> ${escape(s.smart.feasibility)}</p><p>Tự rà cả 5 chữ SMART. Một câu đủ trường vẫn có thể thiếu căn cứ thực tế.</p>`;
      if(p.type==='ux')return `<p><strong>${s.score}/3 điều kiện đã được cải thiện trên bản phác thảo.</strong> Đây là thực hành nhận diện UX, chưa phải đo hiệu quả chuyển đổi thực tế.</p>${resultRows([{ok:!!s.ux.fast,why:'Tốc độ: giảm thời gian chờ giúp khách tiếp cận nội dung; ví dụ minh họa chuyển từ 4,8 giây sang 2,1 giây.'},{ok:!!s.ux.mobile,why:'Di động: nội dung và thao tác phải đọc, chạm được trên màn hình nhỏ.'},{ok:!!s.ux.cta,why:'CTA: làm rõ hành động chính giúp khách biết bước tiếp theo.'}])}`;
      if(p.type==='funnel')return `<p><strong>${s.score}/3 phần trả lời phù hợp.</strong></p><p>${escape(p.why)}</p><p>Hành động cần hướng tới kiểm chứng một giả thuyết; không tự khẳng định nguyên nhân từ số liệu mô tả.</p>`;
      return '';
    }
    function practiceHTML() {
      const p=design.practice,s=state.practice;let work='';
      if(['classify','matrix','match'].includes(p.type))work=`<div class="gl-classification gl-type-${p.type}">${p.items.map((r,i)=>`<div class="gl-task-row"><label for="${prefix}-row-${i}"><span class="gl-row-number">${String(i+1).padStart(2,'0')}</span>${escape(r.text)}</label><div><select id="${prefix}-row-${i}" data-gl-answer="${i}">${selectOptions(p.categories,s.answers[i])}</select><p class="gl-selected-label" ${s.answers[i]===undefined||s.answers[i]===''?'hidden':''}>${escape(p.categories[Number(s.answers[i])]||'')}</p></div></div>`).join('')}</div>`;
      if(p.type==='sequence')work=`<ol class="gl-order">${s.order.map((original,index)=>`<li><span class="gl-row-number">${index+1}</span><span>${escape(p.items[original])}</span><div>${button('move','Lên',`data-pos="${index}" data-delta="-1" aria-label="Đưa ${escape(p.items[original])} lên" ${index===0?'disabled':''}`,'gl-quiet')}${button('move','Xuống',`data-pos="${index}" data-delta="1" aria-label="Đưa ${escape(p.items[original])} xuống" ${index===s.order.length-1?'disabled':''}`,'gl-quiet')}</div></li>`).join('')}</ol>`;
      if(p.type==='calculate')work=`<div class="gl-data-band"><span>10.000 hiển thị</span><span>300 truy cập</span><span>12 chuyển đổi</span><span>1.200.000 đồng</span></div><div class="gl-numbers">${p.fields.map((f,i)=>`<label for="${prefix}-number-${i}">${escape(f.label)}<input id="${prefix}-number-${i}" type="number" min="0" step="any" inputmode="decimal" data-gl-value="${i}" value="${escape(s.values[i]??'')}" placeholder="Tự tính kết quả"></label>`).join('')}</div><p class="gl-small">Nhập số không có dấu phân cách hàng nghìn; ví dụ 100000 đồng. Phần trăm nhập theo đơn vị %, không nhập dạng thập phân.</p>`;
      if(p.type==='smart')work=`<div class="gl-smart-form">${[['audience','Nhóm khách / phạm vi','text','Ví dụ: khách công sở quanh cửa hàng'],['target','Mức đích','number','Nhập một số dương'],['deadline','Thời hạn','date',''],['relevance','Mục tiêu này phù hợp kinh doanh vì…','text','Nối với một kết quả kinh doanh cụ thể']].map(([k,l,t,ph])=>`<label for="${prefix}-smart-${k}">${l}<input id="${prefix}-smart-${k}" type="${t}" ${t==='number'?'min="1" step="1"':''} data-gl-smart="${k}" value="${escape(s.smart[k]||'')}" placeholder="${ph}"></label>`).join('')}<label for="${prefix}-smart-metric">Chỉ số<select id="${prefix}-smart-metric" data-gl-smart="metric"><option value="">Chọn chỉ số…</option>${['lượt đăng ký','lượt truy cập','lượt tiếp cận','đơn hàng'].map(v=>`<option ${s.smart.metric===v?'selected':''}>${v}</option>`).join('')}</select></label><label class="gl-span-all" for="${prefix}-smart-feasibility">Cơ sở khả thi cần kiểm chứng<textarea id="${prefix}-smart-feasibility" rows="3" data-gl-smart="feasibility" placeholder="Ngân sách, dữ liệu nền và năng lực phục vụ nào hỗ trợ mức đích này?">${escape(s.smart.feasibility||'')}</textarea></label></div>`;
      if(p.type==='ux')work=`<div class="gl-ux-workspace"><div class="gl-ux-controls">${[['fast','Tối ưu tốc độ tải'],['mobile','Điều chỉnh hiển thị di động'],['cta','Làm rõ CTA chính']].map(([k,l])=>`<label for="${prefix}-ux-${k}"><input type="checkbox" id="${prefix}-ux-${k}" data-gl-ux="${k}" ${s.ux[k]?'checked':''}>${l}</label>`).join('')}<p class="gl-small">Chuyển từng điều kiện, quan sát thay đổi rồi đối chiếu. Không có dữ liệu nào được gửi ra ngoài.</p></div><div class="gl-ux-preview"><div class="gl-preview-top">BẢN PHÁC THẢO UX · MÔ PHỎNG</div><p class="gl-load-time">${s.ux.fast?'2,1 giây · chờ ngắn hơn':'4,8 giây · chờ lâu'}</p><div class="gl-preview-layout ${s.ux.mobile?'is-readable':'is-cramped'}"><div class="gl-product-mark" aria-hidden="true"></div><div><strong>Sản phẩm dùng luyện tập</strong><p>${s.ux.mobile?'Nội dung đọc được, thao tác vừa màn hình.':'Nội dung khó xem trên màn hình nhỏ…'}</p></div></div><span class="gl-demo-cta ${s.ux.cta?'is-clear':''}">${s.ux.cta?'Đăng ký trải nghiệm':'Thông tin khác / xem thêm…'}</span><p class="gl-small">Nhãn thời gian và giao diện là dữ liệu minh họa, không phải kết quả đo một website thật.</p></div></div>`;
      if(p.type==='funnel')work=`<div class="gl-table-scroll"><table class="gl-funnel-table"><thead><tr><th>Chặng</th><th>Số lượt minh họa</th></tr></thead><tbody>${p.stages.map(r=>`<tr><td>${escape(r.label)}</td><td>${r.value.toLocaleString('vi-VN')}</td></tr>`).join('')}</tbody></table></div><fieldset><legend>Chặng chuyển tiếp nào có tỷ lệ rớt cao nhất?</legend>${radios(p.stages.slice(0,-1).map((r,i)=>r.label+' → '+p.stages[i+1].label),'funnel','data-gl-practice-field="funnelStep"',s.funnelStep??null)}</fieldset><label class="gl-field-label" for="${prefix}-drop-rate">Tỷ lệ rớt ở chặng bạn chọn (%)</label><input id="${prefix}-drop-rate" type="number" min="0" max="100" step="any" data-gl-practice-field="rate" value="${escape(s.rate??'')}" placeholder="Tính rồi nhập tỷ lệ %"><label class="gl-field-label" for="${prefix}-funnel-action">Bạn sẽ làm gì tiếp để tìm nguyên nhân?</label><select id="${prefix}-funnel-action" data-gl-practice-field="action">${selectOptions(p.actions,s.action)}</select>`;
      return `<section class="gl-panel gl-practice" data-practice-type="${p.type}"><p class="gl-kicker">03 · Thử áp dụng</p><h4 tabindex="-1">${escape(p.title)}</h4><p>${escape(p.instruction)}</p><form data-gl-form="practice">${work}<p class="gl-error" role="status">${escape(s.error||'')}</p>${button('check-practice',s.submitted?'Đối chiếu lại câu trả lời':'Kiểm tra lập luận của tôi')}<div class="gl-result" data-gl-result role="status" tabindex="-1" ${s.submitted?'':'hidden'}>${practiceResult()}</div></form><p class="gl-small">Bạn có thể sửa và thử lại. Được đi tiếp sau khi đã thử và xem phản hồi; không cần đoán đúng mới được đọc.</p></section>`;
    }
    function recallHTML() {
      return `<section class="gl-panel gl-recall"><p class="gl-kicker">04 · Nhớ lại khi chưa nhìn đáp án</p><h4 tabindex="-1">Tự nhớ, rồi mới đối chiếu</h4><p>Thử nhớ trước khi mở thẻ hoặc gợi ý. Tự đánh giá sau khi so với ý chính trong bài.</p>${design.recall.map((r,i)=>{
        const a=state.recall[i],type=r.type||'free';let work='';
        if(type==='flashcards')work=`<button type="button" class="vr-card ${a.faceBack?'is-back':''}" id="${prefix}-recall-${i}" data-gl-action="recall-turn" data-index="${i}" aria-pressed="${!!a.faceBack}"><span ${a.faceBack?'hidden':''}><strong>${escape(r.question)}</strong><small>Tự trả lời trong đầu · chạm để lật thẻ</small></span><span ${a.faceBack?'':'hidden'}><strong>${escape(r.model)}</strong><small>Lật về câu hỏi và thử nhớ lại</small></span></button>`;
        else if(type==='cloze')work=`<div class="vr-cloze" id="${prefix}-recall-${i}">${window.MKT101Discovery.sentence(r.exercise,a.values,j=>`data-gl-recall-blank="${j}" data-index="${i}"`)}</div>`;
        else work=`<textarea id="${prefix}-recall-${i}" rows="3" data-gl-recall="${i}" placeholder="Không nhìn bài, tôi nhớ rằng…">${escape(a.text)}</textarea>`;
        const grade=type==='cloze'&&a.shown?window.MKT101Discovery.gradeBlanks(r.exercise,a.values):null;
        return `<section class="gl-recall-item" data-recall-type="${type}"><p><strong>${i+1}. ${type==='flashcards'?'Lật thẻ sau khi tự nhớ':escape(r.question)}</strong></p>${work}<div class="gl-actions">${button('recall-hint','Tôi chưa nhớ · gợi ý nhỏ',`data-index="${i}"`,'gl-quiet')}${type==='flashcards'?'':button('recall-model',a.shown?'Đối chiếu lại':'Đối chiếu sau khi đã thử',`data-index="${i}"`)}</div><p class="gl-hint" ${a.hint?'':'hidden'}>${escape(r.hint)}</p><p class="gl-error" role="status">${escape(a.error||'')}</p><div class="gl-recall-model" ${a.shown?'':'hidden'}>${type==='flashcards'?'':`<p class="gl-kicker">Gợi ý đối chiếu · không phải đáp án duy nhất</p>${grade?`<p>${grade.filter(x=>x.ok).length}/${grade.length} cụm từ khớp gợi ý.</p><p>Đối chiếu: ${grade.map(x=>escape(x.answer)).join(' · ')}</p>`:''}<p>${escape(r.model)}</p>`}<fieldset><legend>Tự đánh giá lượt nhớ của bạn</legend>${[['ok','Tôi đã nêu được ý chính'],['again','Tôi cần nhớ lại lần nữa']].map(([v,t])=>`<label class="gl-rating"><input type="radio" name="${prefix}-rating-${i}" data-gl-rating="${i}" value="${v}" ${a.rating===v?'checked':''}>${t}</label>`).join('')}</fieldset></div></section>`;
      }).join('')}</section>`;
    }
    function finalHTML() {
      return `<section class="gl-panel gl-final"><p class="gl-kicker">05 · Kết nối và giữ lại điều hữu ích</p><h4 tabindex="-1">Cách nghĩ của bạn đã thay đổi ở đâu?</h4><div class="gl-entry-comparison"><p><strong>Nhận định ban đầu:</strong> ${escape(design.entry.type==='text'?(state.entry.reason||design.entry.options[state.entry.selected]):design.entry.options[state.entry.selected])}</p>${state.entry.reason&&design.entry.type!=='text'?`<p><strong>Lý do bạn đã ghi:</strong> ${escape(state.entry.reason)}</p>`:''}<p><strong>Điểm cần đối chiếu:</strong> ${escape(design.entry.why)}</p></div><label class="gl-field-label" for="${prefix}-application">${escape(design.transfer)}</label><textarea id="${prefix}-application" rows="5" data-gl-application placeholder="Tôi sẽ áp dụng vào… Tôi cần kiểm chứng…">${escape(state.application)}</textarea><div class="gl-actions">${button('complete',state.complete?'Lưu lại bản vận dụng':'Lưu bản vận dụng của tôi')}${button('transfer-guide','Mở câu hỏi tự rà soát','','gl-quiet')}</div><p class="gl-error" role="status">${escape(state.finalError||'')}</p><div class="gl-transfer-guide" ${state.guide?'':'hidden'}><strong>Tự rà soát</strong><p>${escape(design.transferGuide)}</p></div><p class="gl-memory"><strong>Một ý để mang theo</strong>${escape(design.memory)}</p>${state.complete?'<p class="gl-complete-message" role="status">Đã lưu một lượt học chủ động. Lần đọc sau, thử trả lời lại các câu “Nhớ lại” trước khi mở ghi chú.</p>':''}<p class="gl-small">Bạn có thể xem lại phần lưu ý, tổng kết và tài liệu tham khảo bên dưới.</p></section>`;
    }
    function render(focusTarget) {
      if(state.stage>unlocked())state.stage=unlocked();
      const statuses=done();
      chrome.innerHTML=`<div class="gl-banner"><div><p class="gl-kicker">MKT101 · Đọc chủ động</p><p class="gl-focus">${escape(design.focus)}</p><p class="gl-caption">Đặt giả thuyết → mở kiến thức → thử → tự nhớ lại → kết nối.</p></div><span class="gl-progress-count">${statuses.filter(Boolean).length}/5 chặng</span></div><progress class="gl-progress" value="${statuses.filter(Boolean).length}" max="5" aria-label="Số chặng đã thực hiện"></progress><nav class="gl-phases" aria-label="Lộ trình bài đọc">${phases.map((p,i)=>`<button type="button" data-gl-action="phase" data-phase="${i}" ${i>unlocked()?'disabled':''} aria-current="${i===state.stage&&!state.full?'step':'false'}"><span>${statuses[i]?'✓':String(i+1).padStart(2,'0')}</span>${p}</button>`).join('')}</nav><div class="gl-tools">${button('full',state.full?'Trở về lộ trình học':'Đọc toàn văn để tra cứu','','gl-quiet')}${button('export','Tải sổ tay của tôi','','gl-quiet')}${button('reset','Học lại bài này','','gl-quiet')}</div><p class="gl-storage" role="status"></p>${resetPending?`<div class="gl-reset-confirm" role="alert"><p>Xóa dự đoán, câu trả lời và ghi chú của riêng bài này trên trình duyệt?</p>${button('confirm-reset','Xóa và bắt đầu lại','','gl-danger')}${button('cancel-reset','Giữ tiến trình','','gl-quiet')}</div>`:''}${state.full?'<p class="gl-full-note">Chế độ tra cứu hiển thị toàn bộ học liệu. Mở toàn văn không tự đánh dấu hoàn thành các hoạt động.</p>':state.stage===0?entryHTML():state.stage===1?`<section class="gl-panel gl-discovery-intro"><p class="gl-kicker">02 · Khám phá từng ý</p><h4 tabindex="-1">Đối chiếu tình huống, rồi mở từng khái niệm</h4><p>Dự đoán của bạn đã được lưu. Mỗi mục có một cách thử khác nhau: chạm, ghép, sắp xếp, dự đoán hoặc ra quyết định trước khi đối chiếu. Đã mở <strong>${state.explored.filter(Boolean).length}/${frames.length}</strong> mục kiến thức; số này không có nghĩa là bạn đã ghi nhớ.</p></section>`:state.stage===2?practiceHTML():state.stage===3?recallHTML():finalHTML()}`;
      prose.hidden=!state.full && !(state.stage===1 || (state.stage===2&&state.practice.submitted) || state.stage===4);
      intro.hidden=!state.full&&state.stage!==1;intro.open=state.full;
      sections.forEach((section,i)=>{section.hidden=!state.full && !(state.stage===1&&(i===0||i===1) || state.stage===2&&state.practice.submitted&&i===2 || state.stage===4&&i>=2);});
      discoveries.forEach((d,i)=>{
        d.gate.hidden=state.full||state.explored[i];d.body.hidden=!state.full&&!state.explored[i];
        d.label.textContent=state.explored[i]?'Đã mở':'Nghĩ trước · mở sau';d.detail.open=state.full||state.opened[i];
        d.engine.render();
        d.feedback.hidden=state.full;
        d.feedback.innerHTML=d.engine.summary()+button('retry-discovery','Thử lại tương tác này',`data-index="${i}"`,'gl-quiet');
        d.before.hidden=!state.notes[i];d.before.textContent=state.notes[i]?'Giả thuyết đã lưu ở lượt trước: '+state.notes[i]:'';

      });
      footer.innerHTML=state.full?'':state.stage===1?`<p class="gl-small">Mở ${frames.length} mục kiến thức để có đủ chất liệu thử áp dụng.</p>${button('to-practice','Mang kiến thức vào tình huống',`${state.explored.every(Boolean)?'':'disabled'}`)}`:state.stage===2?button('to-recall','Khép lời giải · thử nhớ lại',`${state.practice.submitted?'':'disabled'}`):state.stage===3?`<p class="gl-small">Tự thử và tự đối chiếu cả hai câu trước khi kết nối.</p>${button('to-final','Đối chiếu dự đoán & vận dụng',`${statuses[3]?'':'disabled'}`)}`:'';
      if(state.stage===0&&state.entry.submitted){chrome.querySelectorAll('[data-gl-entry]').forEach(e=>e.disabled=true);}
      if(state.stage===3&&state.recall.some(r=>r.shown||r.text)){const again=document.createElement('div');again.className='gl-recall-again';again.innerHTML=button('new-recall','Tạo lượt tự nhớ mới','','gl-quiet')+'<p class="gl-small">Để trống ô trả lời và ẩn gợi ý. Ba lượt cũ gần nhất được giữ trong sổ tay tải về.</p>';chrome.querySelector('.gl-recall').append(again);}
      save();
      if(focusTarget){ const el=panel.querySelector(focusTarget);if(el){el.focus({preventScroll:true});el.scrollIntoView({behavior:'auto',block:'start'});} }
      requestAnimationFrame(()=>drawSourceConnectors(panel));
    }
    function invalidatePractice() {state.practice.submitted=false;state.practice.error='';state.complete=false;panel.querySelector('[data-gl-result]')?.setAttribute('hidden','');const next=footer.querySelector('[data-gl-action="to-recall"]');if(next)next.disabled=true;lightProgress();}
    function checkPractice() {
      const p=design.practice,s=state.practice;let score=0,error='';
      if(['classify','matrix','match'].includes(p.type)) {if(p.items.some((_,i)=>s.answers[i]===undefined||s.answers[i]===''))error='Hãy thử phân loại đủ các hàng trước khi đối chiếu.';else score=p.items.filter((r,i)=>Number(s.answers[i])===r.answer).length;}
      if(p.type==='sequence')score=s.order.filter((v,i)=>v===i).length;
      if(p.type==='calculate'){if(p.fields.some((_,i)=>s.values[i]===undefined||String(s.values[i]).trim()===''||!Number.isFinite(Number(String(s.values[i]).replace(',','.')))||Number(String(s.values[i]).replace(',','.'))<0))error='Hãy nhập một kết quả số không âm cho cả ba chỉ số.';else score=p.fields.filter((r,i)=>Math.abs(Number(String(s.values[i]).replace(',','.'))-r.answer)<0.001).length;}
      if(p.type==='smart'){const a=s.smart;if(!String(a.audience||'').trim()||!a.metric||!(Number(a.target)>0)||!/^\d{4}-\d{2}-\d{2}$/.test(a.deadline||'')||String(a.relevance||'').trim().length<8||String(a.feasibility||'').trim().length<10)error='Điền nhóm khách, chỉ số, mức đích dương, thời hạn và nêu rõ cơ sở phù hợp, khả thi. Không chỉ ghi “có” hoặc “được”.';}
      if(p.type==='ux')score=Object.values(s.ux).filter(Boolean).length;
      if(p.type==='funnel'){if(s.funnelStep===undefined||s.funnelStep===''||s.rate===undefined||s.rate===''||!Number.isFinite(Number(s.rate))||Number(s.rate)<0||Number(s.rate)>100||s.action===undefined||s.action==='')error='Hãy chọn một chặng, nhập tỷ lệ rớt từ 0 tới 100% và chọn hành động tiếp theo.';else{score+=(Number(s.funnelStep)===p.answer?1:0);score+=(Math.abs(Number(s.rate)-80)<0.001?1:0);score+=(Number(s.action)===p.actionAnswer?1:0);}}
      s.error=error;s.submitted=!error;s.score=score;render(error?'.gl-practice .gl-error':'.gl-result');
    }
    function exportNotes() {
      const p=design.practice,s=state.practice;
      const practiceNotes=['HOẠT ĐỘNG ÁP DỤNG',p.title];
      if(p.items&&p.categories)practiceNotes.push(...p.items.map((r,i)=>r.text+' → '+(s.answers[i]===undefined||s.answers[i]===''?'Chưa chọn':p.categories[Number(s.answers[i])]||'Chưa chọn')));
      if(p.type==='sequence')practiceNotes.push(s.order.map(i=>p.items[i]).join(' → '));
      if(p.type==='calculate')practiceNotes.push(...p.fields.map((f,i)=>f.label+': '+(s.values[i]??'Chưa ghi')));
      if(p.type==='smart')practiceNotes.push(...Object.entries(s.smart).map(([k,v])=>({audience:'Nhóm khách',target:'Mức đích',deadline:'Thời hạn',metric:'Chỉ số',relevance:'Phù hợp kinh doanh',feasibility:'Cơ sở cần kiểm chứng'}[k]||k)+': '+v));
      if(p.type==='ux')practiceNotes.push('Điều kiện đã chọn: '+Object.entries(s.ux).filter(([,v])=>v).map(([k])=>({fast:'Tốc độ',mobile:'Di động',cta:'CTA'}[k])).join(', '));
      if(p.type==='funnel'){const n=Number(s.funnelStep);practiceNotes.push('Chặng đã chọn: '+(s.funnelStep===undefined?'Chưa chọn':p.stages[n].label+' → '+p.stages[n+1].label),'Tỷ lệ: '+(s.rate??'Chưa ghi')+'%','Hành động: '+(p.actions[Number(s.action)]||'Chưa chọn'));}
      const history=(state.previousRecall||[]).flatMap((round,n)=>['Lượt trước '+(n+1),...round.flatMap((r,i)=>[design.recall[i]?.question||'',r.text||(r.values?.filter(Boolean).join(' · '))||(r.shown?'Đã lật/đối chiếu thẻ':'Chưa thử')])]);
      const lines=[panel.dataset.lessonTitle,'MKT101 — SỔ TAY HỌC CHỦ ĐỘNG','', 'DỰ ĐOÁN BAN ĐẦU',(design.entry.type==='text'?state.entry.reason:design.entry.options[state.entry.selected])||'Chưa ghi',state.entry.reason||'', '', 'KHÁM PHÁ TƯƠNG TÁC',...design.discoveries.flatMap((d,i)=>[d.question,discoveries[i].engine.describe(),state.notes[i]?'Ghi chú cũ: '+state.notes[i]:'']), '',...practiceNotes,'', 'TỰ NHỚ LẠI',...design.recall.flatMap((r,i)=>[r.question,state.recall[i].text||(state.recall[i].values?.filter(Boolean).join(' · '))||(state.recall[i].shown?'Đã lật/đối chiếu thẻ':'Chưa thử'),'Tự đánh giá: '+(state.recall[i].rating==='ok'?'Đã nêu ý chính':state.recall[i].rating==='again'?'Cần nhớ lại':'Chưa đối chiếu')]),'',...history,'', 'VẬN DỤNG',design.transfer,state.application||'(Chưa ghi)', '', 'Ý MANG THEO',design.memory];
      const blob=new Blob(['\uFEFF'+lines.join('\n')],{type:'text/plain;charset=utf-8'});const url=URL.createObjectURL(blob);const a=document.createElement('a');a.href=url;a.download=`MKT101_${id}_So_Tay.txt`;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
    }
    function act(action, target) {
      const index=Number(target.dataset.index);
      if(action==='commit-entry'){if(state.entry.selected===null && (design.entry.type!=='text'||state.entry.reason.trim().length<8)){state.entry.error=design.entry.type==='text'?'Viết một bản nháp ngắn để cuối bài đối chiếu.':'Chọn một nhận định để bắt đầu; bạn chưa cần chọn đúng.';render('.gl-entry .gl-error');return;}state.entry.error='';state.entry.submitted=true;state.stage=1;state.full=false;render('.gl-discovery-intro h4');return;}
      if(action==='phase'){const n=Number(target.dataset.phase);if(n<=unlocked()){state.stage=n;state.full=false;render('.gl-panel h4');}return;}
      if(action==='full'){state.full=!state.full;render('.gl-tools button');return;}
      if(action==='reset'){resetPending=true;render('.gl-reset-confirm button');return;}
      if(action==='cancel-reset'){resetPending=false;render('.gl-tools button');return;}
      if(action==='confirm-reset'){state=defaults();resetPending=false;render('.gl-entry h4');return;}
      if(action==='export'){exportNotes();return;}
      if(action==='retry-discovery'){state.discovery[index]={};state.explored[index]=false;state.opened[index]=true;state.complete=false;state.stage=1;render();discoveries[index].gate.querySelector('button')?.focus({preventScroll:true});return;}
      if(action==='to-practice'&&state.explored.every(Boolean)){state.stage=2;render('.gl-practice h4');return;}
      if(action==='check-practice'){checkPractice();return;}
      if(action==='move'){const pos=Number(target.dataset.pos),to=pos+Number(target.dataset.delta);if(to<0||to>=state.practice.order.length)return;[state.practice.order[pos],state.practice.order[to]]=[state.practice.order[to],state.practice.order[pos]];invalidatePractice();render();panel.querySelector(`[data-gl-action="move"][data-pos="${to}"]:not([disabled])`)?.focus({preventScroll:true});return;}
      if(action==='to-recall'&&state.practice.submitted){state.stage=3;render('.gl-recall h4');return;}
      if(action==='new-recall'){state.previousRecall=[...(state.previousRecall||[]),JSON.parse(JSON.stringify(state.recall))].slice(-3);state.recall=defaults().recall;state.complete=false;state.stage=3;render('.gl-recall h4');return;}
      if(action==='recall-hint'){state.recall[index].hint=true;state.recall[index].error='';render(`#${prefix}-recall-${index}`);return;}
      if(action==='recall-turn'){const r=state.recall[index];r.faceBack=!r.faceBack;r.shown=true;r.error='';render(`#${prefix}-recall-${index}`);return;}
      if(action==='recall-model'){const r=state.recall[index],c=design.recall[index];const attempted=c.type==='cloze'?c.exercise.blanks.every((_,j)=>String(r.values[j]||'').trim()):String(r.text).trim().length>=5;if(!attempted&&!r.hint){r.error='Thử ghi điều bạn nhớ, hoặc xin một gợi ý nhỏ nếu đang bí.';}else{r.shown=true;r.error='';}render(`#${prefix}-recall-${index}`);return;}
      if(action==='to-final'&&done()[3]){state.stage=4;render('.gl-final h4');return;}
      if(action==='transfer-guide'){state.guide=true;render('.gl-transfer-guide');return;}
      if(action==='complete'){if(String(state.application).trim().length<12){state.finalError='Ghi một cách áp dụng hoặc một giả định cần kiểm chứng, thay vì chỉ ghi “đã hiểu”.';render(`#${prefix}-application`);}else{state.complete=true;state.guide=true;state.finalError='';render('.gl-complete-message');}return;}
    }
    panel.addEventListener('click',event=>{const t=event.target.closest('[data-gl-action]');if(t&&panel.contains(t)&&!t.disabled)act(t.dataset.glAction,t);});
    panel.addEventListener('submit',event=>{const f=event.target.closest('[data-gl-form]');if(!f)return;event.preventDefault();act(f.dataset.glForm==='entry'?'commit-entry':'check-practice',f);});
    panel.addEventListener('input',event=>{
      const t=event.target;if(t.dataset.glEntry){state.entry[t.dataset.glEntry]=t.dataset.glEntry==='selected'?Number(t.value):t.value;}
      if(t.dataset.glNote!==undefined)state.notes[Number(t.dataset.glNote)]=t.value;
      if(t.dataset.glAnswer!==undefined){state.practice.answers[Number(t.dataset.glAnswer)]=t.value;const label=t.closest('.gl-task-row').querySelector('.gl-selected-label');label.textContent=design.practice.categories[Number(t.value)]||'';label.hidden=t.value==='';invalidatePractice();}
      if(t.dataset.glValue!==undefined){state.practice.values[Number(t.dataset.glValue)]=t.value;invalidatePractice();}
      if(t.dataset.glSmart){state.practice.smart[t.dataset.glSmart]=t.value;invalidatePractice();}
      if(t.dataset.glPracticeField){state.practice[t.dataset.glPracticeField]=t.value;invalidatePractice();}
      if(t.dataset.glRecallBlank!==undefined){const r=state.recall[Number(t.dataset.index)];r.values[Number(t.dataset.glRecallBlank)]=t.value;r.shown=false;r.rating='';t.closest('.gl-recall-item').querySelector('.gl-recall-model').hidden=true;state.complete=false;t.closest('.gl-recall-item').querySelectorAll('[data-gl-rating]').forEach(x=>x.checked=false);const next=footer.querySelector('[data-gl-action="to-final"]');if(next)next.disabled=true;lightProgress();}
      if(t.dataset.glRecall!==undefined){state.recall[Number(t.dataset.glRecall)].text=t.value;state.recall[Number(t.dataset.glRecall)].shown=false;state.recall[Number(t.dataset.glRecall)].rating='';t.closest('.gl-recall-item').querySelector('.gl-recall-model').hidden=true;state.complete=false;t.closest('.gl-recall-item').querySelectorAll('[data-gl-rating]').forEach(r=>r.checked=false);const next=footer.querySelector('[data-gl-action="to-final"]');if(next)next.disabled=true;lightProgress();}
      if(t.dataset.glRating!==undefined){state.recall[Number(t.dataset.glRating)].rating=t.value;footer.querySelector('[data-gl-action="to-final"]').disabled=!done()[3];lightProgress();}
      if(t.hasAttribute('data-gl-application')){state.application=t.value;state.complete=false;const old=panel.querySelector('.gl-complete-message');if(old)old.hidden=true;lightProgress();}
      save();
    });
    panel.addEventListener('change',event=>{const t=event.target;if(t.dataset.glUx){const focus=t.id;state.practice.ux[t.dataset.glUx]=t.checked;invalidatePractice();render();panel.querySelector('#'+focus)?.focus({preventScroll:true});}});
    panel.dataset.guidedReady='true';instances.set(id,{panel,design,getState:()=>JSON.parse(JSON.stringify(state)),render});render();
  }

  // Draw actual boundary-to-boundary connections; routes adapt to folded content and screen width.
  function drawSourceConnectors(root) {
    root.querySelectorAll('.marketing-visual').forEach(figure=>{
      if(!figure.getClientRects().length)return;
      const nodes=new Map([...figure.querySelectorAll('[data-flow-node]')].map(n=>[n.dataset.flowNode,n]));
      const edgeElements=[...figure.querySelectorAll('[data-flow-edge]')];if(!edgeElements.length)return;
      const edges=edgeElements.map(el=>{const m=el.dataset.flowEdge.match(/^(.*?)(->|--)(.*?)$/);return m?{from:m[1],to:m[3],directed:m[2]==='->'}:null;}).filter(Boolean);
      const fb=figure.getBoundingClientRect();const rect=n=>{const r=n.getBoundingClientRect();return{x:r.x-fb.x,y:r.y-fb.y,w:r.width,h:r.height};};
      const r=new Map([...nodes].map(([key,n])=>[key,rect(n)]));
      const W=fb.width,H=fb.height;let paths='';
      const marker='gl-arrow-'+figure.dataset.sourceGraph+'-'+figure.closest('.lesson-panel').id;
      const path=(d,directed)=>`<path d="${d}" ${directed?`marker-end="url(#${marker})"`:''}/>`;
      const hasMerge=edges.some(e=>edges.filter(x=>x.to===e.to).length>1);
      const narrow=innerWidth<=600;
      const mergeTargets=[...new Set(edges.filter(e=>edges.filter(x=>x.to===e.to).length>1).map(e=>e.to))];
      for(const targetId of mergeTargets){
        const incoming=edges.filter(e=>e.to===targetId),target=r.get(targetId);if(!target)continue;
        const tx=target.x+target.w/2,joinY=target.y-12;
        if(narrow){const rail=Math.min(W-5,Math.max(...incoming.map(e=>{const a=r.get(e.from);return a.x+a.w;}))+10);const top=Math.min(...incoming.map(e=>{const a=r.get(e.from);return a.y+a.h/2;}));for(const e of incoming){const a=r.get(e.from);paths+=path(`M${a.x+a.w},${a.y+a.h/2}H${rail}`,false);}paths+=path(`M${rail},${top}V${joinY}H${tx}V${target.y}`,true);}
        else{for(const e of incoming){const a=r.get(e.from),sx=a.x+a.w/2;paths+=path(`M${sx},${a.y+a.h}V${joinY}H${tx}`,false);}paths+=path(`M${tx},${joinY}V${target.y}`,true);}
      }
      for(const e of edges){if(mergeTargets.includes(e.to))continue;const a=r.get(e.from),b=r.get(e.to);if(!a||!b)continue;const ax=a.x+a.w/2,bx=b.x+b.w/2;
        if(b.y>=a.y+a.h-1){const mid=(a.y+a.h+b.y)/2;paths+=path(`M${ax},${a.y+a.h}V${mid}H${bx}V${b.y}`,e.directed);}
        else if(b.y+b.h<=a.y+1){if(figure.dataset.sourceGraph==='POEM'){const rail=Math.max(5,Math.min(a.x,b.x)-12);paths+=path(`M${a.x},${a.y+a.h/2}H${rail}V${b.y+b.h/2}H${b.x}`,e.directed);}else{const rail=Math.min(W-5,Math.max(a.x+a.w,b.x+b.w)+12);paths+=path(`M${a.x+a.w},${a.y+a.h/2}H${rail}V${b.y+b.h/2}H${b.x+b.w}`,e.directed);}}
        else if(b.x>a.x){paths+=path(`M${a.x+a.w},${a.y+a.h/2}H${b.x}`,e.directed);}
        else{paths+=path(`M${a.x},${a.y+a.h/2}H${b.x+b.w}`,e.directed);}
      }
      let svg=figure.querySelector(':scope > .gl-flow-lines');if(!svg){svg=document.createElementNS('http://www.w3.org/2000/svg','svg');svg.classList.add('gl-flow-lines');svg.setAttribute('aria-hidden','true');figure.append(svg);}
      svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.innerHTML=`<defs><marker id="${marker}" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z" fill="#94a3b8" stroke="none"/></marker></defs><g fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-linejoin="round">${paths}</g>`;
      figure.classList.add('gl-connected');
    });
  }
  function start(){document.querySelectorAll('.lesson-panel').forEach(panel=>{const d=catalogue[panel.id.replace('panel-','')];if(d)initialize(panel,d);});}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
  let timer;window.addEventListener('resize',()=>{clearTimeout(timer);timer=setTimeout(()=>document.querySelectorAll('.lesson-panel:not(.hidden)').forEach(drawSourceConnectors),120);});
  document.addEventListener('toggle',event=>{if(event.target.matches?.('details'))requestAnimationFrame(()=>drawSourceConnectors(event.target.closest('.lesson-panel')||document));},true);
  if('ResizeObserver'in window){const observer=new ResizeObserver(entries=>{for(const e of entries)if(e.target.getClientRects().length)requestAnimationFrame(()=>drawSourceConnectors(e.target));});document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('.lesson-panel').forEach(p=>observer.observe(p)));}
  window.MKT101ActiveReading={getState:id=>instances.get(id)?.getState(),version:2};
})();
