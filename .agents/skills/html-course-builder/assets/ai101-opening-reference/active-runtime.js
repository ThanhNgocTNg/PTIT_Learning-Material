(()=>{
'use strict';
const catalogue=window.AI101_ACTIVE||{},E=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const B=(a,t,attrs='',cls='')=>`<button type="button" class="gl-button ${cls}" data-ar-action="${a}" ${attrs}>${t}</button>`;
const phases=['Khởi động','Khám phá','Thử áp dụng','Tự nhớ lại','Kết nối'],instances=new Map();
function init(panel,d){
 const id=panel.id.replace('panel-',''),prefix='ar-'+id,key='AI101:active-reading:v1:'+id,prose=panel.querySelector(':scope>.prose');
 const sections=[...prose.querySelectorAll(':scope>.lesson-section-card')];
 const sectionNumber=el=>Number(el.querySelector(':scope>h2')?.textContent.match(/^\s*(\d+)/)?.[1]);
 const theory=sections.find(el=>sectionNumber(el)===3),frames=[...theory.querySelectorAll(':scope>.lesson-subsection-frame')];
 if(frames.length!==d.discoveries.length)throw Error('Source coverage mismatch '+id);
 const defaults=()=>({stage:0,full:false,entry:{},entryDone:false,discovery:frames.map(()=>({})),explored:frames.map(()=>false),opened:frames.map(()=>false),practice:{},practiceDone:false,recall:d.recall.map(()=>({text:'',values:[],shown:false,faceBack:false,hint:false,rating:'',error:''})),history:[],application:'',complete:false,guide:false});
 let state=defaults(),storage=true,resetPending=false;
 try{const raw=JSON.parse(localStorage.getItem(key)||'null');if(raw&&typeof raw==='object'){
  const start=defaults();state={...start,...raw};state.entry=raw.entry&&typeof raw.entry==='object'?raw.entry:{};state.practice=raw.practice&&typeof raw.practice==='object'?raw.practice:{};
  for(const name of ['discovery','explored','opened'])state[name]=start[name].map((v,i)=>name==='discovery'?(raw[name]?.[i]&&typeof raw[name][i]==='object'?raw[name][i]:{}):raw[name]?.[i]===true);
  state.recall=start.recall.map((v,i)=>({...v,...raw.recall?.[i],values:Array.isArray(raw.recall?.[i]?.values)?raw.recall[i].values:[]}));
  state.history=Array.isArray(raw.history)?raw.history.slice(-3):[];state.stage=Number.isInteger(raw.stage)?Math.max(0,Math.min(4,raw.stage)):0;
 }}catch(_){storage=false;}
 const done=()=>[state.entryDone,state.explored.every(Boolean),state.practiceDone,state.recall.every(r=>r.shown&&['ok','again'].includes(r.rating)),state.complete];
 const unlocked=()=>{const n=done().slice(0,4).findIndex(v=>!v);return n<0?4:n;};
 function save(){try{localStorage.setItem(key,JSON.stringify(state));}catch(_){storage=false;}panel.querySelectorAll('.gl-storage').forEach(e=>e.textContent=storage?'Tiến trình lưu trên trình duyệt này. Tải sổ tay để mang theo.':'Chưa lưu được trên trình duyệt; hãy tải sổ tay trước khi đóng trang.');}
 const chrome=document.createElement('div');chrome.className='gl-shell ar-shell';prose.before(chrome);
 const foot=document.createElement('div');foot.className='gl-footer';prose.after(foot);prose.classList.add('gl-source');
 const entryEngine=AI101Discovery.create({config:d.entry,prefix:prefix+'-entry',read:()=>state.entry,save,complete:()=>{state.entryDone=true;state.stage=1;state.full=false;render('.gl-discovery-intro h4');}});
 const practiceEngine=AI101Discovery.create({config:{...d.practice,submitLabel:'Đối chiếu lượt áp dụng'},prefix:prefix+'-practice',read:()=>state.practice,save,complete:()=>{state.practiceDone=true;render('.ar-practice-feedback');}});
 const discoveries=frames.map((frame,i)=>{
  const cfg=d.discoveries[i],lab=cfg.type==='lab',detail=document.createElement('details');detail.className='lesson-subsection-frame gl-discovery';detail.dataset.discovery=i;
  const summary=document.createElement('summary'),heading=frame.querySelector(':scope>h3'),mark=document.createElement('span'),label=document.createElement('span');mark.className='gl-discovery-mark';mark.textContent=String(i+1).padStart(2,'0');label.className='gl-discovery-label';summary.append(mark,heading,label);
  const gate=document.createElement('div');gate.className='gl-discovery-gate';
  const body=document.createElement('div');body.className='gl-discovery-body';body.tabIndex=-1;
  const feedback=document.createElement('aside');feedback.className='dv-source-feedback';body.append(feedback);
  if(d.sourceNotes?.[i]){const note=document.createElement('aside');note.className='gl-source-note';note.textContent=d.sourceNotes[i];const ref=document.createElement('a');ref.href=id==='s7-l2'?'https://publicpolicy.google/article/answering-the-biggest-questions-about-generative-ai-at-google/':'https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf';ref.textContent=id==='s7-l2'?'Tham khảo thêm: Google về giới hạn của AI tạo sinh':'Tham khảo thêm: NIST AI RMF về kiểm thử và quản lý rủi ro';ref.target='_blank';ref.rel='noopener noreferrer';note.append(document.createElement('br'),ref);body.append(note);}
  if(lab){const note=document.createElement('p');note.className='ar-lab-note';note.textContent='Đọc đường dẫn và ảnh thật, rồi tự bấm/nhập trong cửa sổ mô phỏng bên dưới. Mở hướng dẫn ghi nhận đã xem, không ghi nhận đã hoàn thành thao tác.';body.append(note);}
  [...frame.childNodes].forEach(n=>body.append(n));
  let engine=null;if(!lab){engine=AI101Discovery.create({config:cfg,prefix:prefix+'-d'+i,read:()=>state.discovery[i],save,complete:()=>{state.explored[i]=true;state.opened[i]=true;render();body.focus({preventScroll:true});}});gate.append(engine.element);}
  detail.append(summary,gate,body);frame.replaceWith(detail);
  detail.addEventListener('toggle',()=>{if(!state.full){state.opened[i]=detail.open;if(lab&&detail.open&&state.stage===1){state.explored[i]=true;label.textContent='Đã mở hướng dẫn';light();}save();}});
  return {detail,label,gate,body,feedback,engine,lab};
 });
 function light(){
  const ds=done();panel.querySelectorAll('.gl-phases button').forEach((b,i)=>{b.disabled=i>unlocked();b.firstElementChild.textContent=ds[i]?'✓':String(i+1).padStart(2,'0');});
  panel.querySelectorAll('.gl-progress-count').forEach(e=>e.textContent=ds.filter(Boolean).length+'/5 chặng');panel.querySelectorAll('progress.gl-progress').forEach(e=>e.value=ds.filter(Boolean).length);
  const next=foot.querySelector('[data-ar-action="next"]');if(next)next.disabled=!ds[state.stage];
 }
 function recallHTML(){return `<section class="gl-panel gl-recall"><p class="gl-kicker">04 · Tự nhớ lại</p><h4 tabindex="-1">Khép phần nguồn, gọi lại ý chính</h4><p>Thử nhớ trước khi mở gợi ý; sau đó tự đánh giá theo điều đã nhớ được.</p>${d.recall.map((r,i)=>{
  const a=state.recall[i];let work='';
  if(r.type==='flashcards')work=`<button type="button" class="vr-card ${a.faceBack?'is-back':''}" data-ar-action="recall-turn" data-index="${i}" aria-pressed="${!!a.faceBack}"><span ${a.faceBack?'hidden':''}><strong>${E(r.question)}</strong><small>Tự nhớ rồi lật thẻ</small></span><span ${a.faceBack?'':'hidden'}><strong>${E(r.model)}</strong><small>Lật về câu hỏi để thử lại</small></span></button>`;
  else if(r.type==='cloze')work=`<p><strong>${E(r.question)}</strong></p><div class="vr-cloze">${AI101Discovery.sentence(r.exercise,a.values,j=>`data-ar-recall-blank="${j}" data-index="${i}"`)}</div>`;
  else work=`<label for="${prefix}-recall-${i}"><strong>${E(r.question)}</strong></label><textarea id="${prefix}-recall-${i}" data-ar-recall="${i}" rows="3" placeholder="Theo điều tôi còn nhớ…">${E(a.text)}</textarea>`;
  const grade=r.type==='cloze'&&a.shown?AI101Discovery.gradeBlanks(r.exercise,a.values):null;
  return `<section class="gl-recall-item" data-recall-type="${r.type}" data-recall-index="${i}"><p class="ar-recall-format">${i+1} · ${r.type==='flashcards'?'THẺ NHỚ':r.type==='cloze'?'ĐIỀN KHUYẾT':'TỰ DIỄN ĐẠT'}</p>${work}<div class="gl-actions">${B('recall-hint','Gợi ý khi đang bí',`data-index="${i}"`,'gl-quiet')}${r.type==='flashcards'?'':B('recall-model','Đối chiếu sau khi thử',`data-index="${i}"`)}</div><p class="gl-hint" ${a.hint?'':'hidden'}>${E(r.hint)}</p><p class="gl-error" role="status">${E(a.error)}</p><div class="gl-recall-model" ${a.shown?'':'hidden'}>${r.type==='flashcards'?'':`${grade?'<p>'+grade.filter(x=>x.ok).length+'/'+grade.length+' cụm khớp gợi ý; đối chiếu: '+grade.map(x=>E(x.answer)).join(' · ')+'</p>':''}<p>${E(r.model)}</p>`}<fieldset><legend>Tự đánh giá lượt nhớ</legend>${[['ok','Tôi đã nhớ ý chính'],['again','Tôi cần nhớ lại lần nữa']].map(([v,t])=>`<label class="gl-rating"><input type="radio" name="${prefix}-rating-${i}" data-ar-rating="${i}" value="${v}" ${a.rating===v?'checked':''}>${t}</label>`).join('')}</fieldset></div></section>`;
 }).join('')}<div class="gl-actions">${B('new-recall','Bắt đầu lượt nhớ mới','','gl-quiet')}</div><p class="gl-small">Ba lượt cũ gần nhất được giữ trong sổ tay tải về.</p></section>`;}
 function finalHTML(){return `<section class="gl-panel gl-final"><p class="gl-kicker">05 · Kết nối</p><h4 tabindex="-1">So cách nghĩ trước và sau khi đọc</h4><details class="ar-initial" open><summary>Lượt mở bài bạn đã lưu</summary><pre>${E(entryEngine.describe())}</pre><div>${entryEngine.summary()}</div></details><label class="gl-field-label" for="${prefix}-application">${E(d.transfer)}</label><textarea id="${prefix}-application" data-ar-application rows="5" placeholder="Tôi sẽ áp dụng vào… Điều còn cần kiểm chứng là…">${E(state.application)}</textarea><div class="gl-actions">${B('complete','Lưu bản vận dụng')+B('guide','Câu hỏi tự rà','','gl-quiet')}</div><p class="gl-error" role="status">${E(state.finalError||'')}</p><p class="gl-transfer-guide" ${state.guide?'':'hidden'}>Bạn đã nêu hoàn cảnh cụ thể, căn cứ cần kiểm và người chịu trách nhiệm chưa? Hãy chỉ ra một điều cách nghĩ đã thay đổi từ lượt mở bài.</p><p class="gl-memory"><strong>Một ý mang theo</strong>${E(d.memory)}</p>${state.complete?'<p class="gl-complete-message" role="status">Đã lưu một lượt học. Đây không phải chứng nhận thành thạo.</p>':''}</section>`;}
 function render(focus){
  if(state.stage>unlocked())state.stage=unlocked();const ds=done();
  chrome.innerHTML=`<div class="gl-banner"><div><p class="gl-kicker">AI101 · Đọc chủ động</p><p class="gl-focus">${E(d.focus)}</p><p class="gl-caption">Thử trước · khám phá dần · tự nhớ · vận dụng</p></div><span class="gl-progress-count">${ds.filter(Boolean).length}/5 chặng</span></div><progress class="gl-progress" value="${ds.filter(Boolean).length}" max="5" aria-label="Số chặng đã thực hiện"></progress><nav class="gl-phases" aria-label="Lộ trình bài đọc">${phases.map((p,i)=>`<button type="button" data-ar-action="phase" data-phase="${i}" ${i>unlocked()?'disabled':''} aria-current="${i===state.stage&&!state.full?'step':'false'}"><span>${ds[i]?'✓':String(i+1).padStart(2,'0')}</span>${p}</button>`).join('')}</nav><div class="gl-tools">${B('full',state.full?'Về lộ trình học':'Đọc toàn văn để tra cứu','','gl-quiet')+B('export','Tải sổ tay','','gl-quiet')+B('reset','Học lại bài này','','gl-quiet')}</div><p class="gl-storage" role="status"></p>${resetPending?`<div class="gl-reset-confirm" role="alert"><p>Xóa riêng lượt học và ghi chú của bài này?</p>${B('confirm-reset','Xóa và học lại','','gl-danger')+B('cancel-reset','Giữ tiến trình','','gl-quiet')}</div>`:''}${state.full?'<p class="gl-full-note">Toàn văn giữ đầy đủ học liệu, ảnh và mô phỏng. Mở tra cứu không tự hoàn thành hoạt động.</p>':state.stage===0?`<section class="gl-panel ar-entry"><p class="gl-kicker">01 · Thử trước khi đọc</p><h4 tabindex="-1">${E(d.entry.title)}</h4><p class="gl-small">Chưa cần đúng. Giữ lượt thử này để cuối bài đối chiếu.</p><div class="ar-entry-host"></div></section>`:state.stage===1?`<section class="gl-panel gl-discovery-intro"><p class="gl-kicker">02 · Khám phá theo từng ý</p><h4 tabindex="-1">Thử, đọc rồi nối lại điều đã biết</h4><p>Mỗi mục có một thao tác phù hợp. Với mục công cụ, đọc ảnh và luyện trực tiếp. Đã mở ${state.explored.filter(Boolean).length}/${frames.length} mục; con số này không chứng nhận đã nhớ.</p></section>`:state.stage===2?`<section class="gl-panel gl-practice"><p class="gl-kicker">03 · Thử áp dụng</p><h4 tabindex="-1">Dùng điều vừa học cho một ca khác</h4><div class="ar-practice-host"></div><aside class="ar-practice-feedback" tabindex="-1" ${state.practiceDone?'':'hidden'}>${practiceEngine.summary()}${B('retry-practice','Thử lại hoạt động này','','gl-quiet')}</aside></section>`:state.stage===3?recallHTML():finalHTML()}`;
  if(!state.full&&state.stage===0){entryEngine.render();chrome.querySelector('.ar-entry-host').append(entryEngine.element);}
  if(!state.full&&state.stage===2&&!state.practiceDone){practiceEngine.render();chrome.querySelector('.ar-practice-host').append(practiceEngine.element);}
  prose.hidden=!state.full&&state.stage!==1&&state.stage!==4;
  sections.forEach(el=>{const n=sectionNumber(el);el.hidden=!state.full&&!((state.stage===1&&n<=3)||(state.stage===4&&n>=4));});
  discoveries.forEach((x,i)=>{
   x.detail.open=state.full||state.opened[i];x.gate.hidden=x.lab||state.full||state.explored[i];x.body.hidden=!state.full&&!x.lab&&!state.explored[i];
   x.label.textContent=x.lab?(state.explored[i]?'Đã mở hướng dẫn':'Ảnh & mô phỏng'):state.explored[i]?'Đã mở':AI101Discovery.names[d.discoveries[i].type];
   if(x.engine){x.engine.render();x.feedback.hidden=state.full;x.feedback.innerHTML=x.engine.summary()+B('retry-discovery','Thử lại tương tác này',`data-index="${i}"`,'gl-quiet');}else x.feedback.hidden=true;
  });
  foot.innerHTML=state.full||state.stage===0||state.stage===4?'':`<p class="gl-small">${state.stage===1?'Mở các mục để có đủ chất liệu áp dụng.':state.stage===2?'Đối chiếu lượt thử trước khi tự nhớ.':'Tự thử và tự đánh giá cả hai mục nhớ lại.'}</p>${B('next',state.stage===1?'Thử trên một ca khác':state.stage===2?'Khép học liệu · tự nhớ lại':'Kết nối với công việc của tôi',ds[state.stage]?'':'disabled')}`;
  panel.dataset.activeStage=state.full?'reference':state.stage;save();
  if(focus){const target=panel.querySelector(focus);target?.focus({preventScroll:true});target?.scrollIntoView({block:'start',behavior:'auto'});}
  requestAnimationFrame(()=>window.dispatchEvent(new Event('resize')));
 }
 function exportNotes(){
  const recallNotes=(round)=>round.flatMap((a,i)=>[d.recall[i].question,a.text||a.values?.filter(Boolean).join(' · ')||(a.shown?'Đã lật/đối chiếu thẻ':'Chưa thử'),'Tự đánh giá: '+(a.rating||'chưa ghi')]);
  const lines=['AI101 — '+panel.dataset.lessonTitle,'SỔ TAY CỦA TÔI','','LƯỢT MỞ BÀI',entryEngine.describe(),'','KHÁM PHÁ',...discoveries.flatMap((x,i)=>[d.discoveries[i].sourceHeading,x.lab?'Hướng dẫn đã mở: '+state.explored[i]:x.engine.describe()]),'','ÁP DỤNG',practiceEngine.describe(),'','NHỚ LẠI',...recallNotes(state.recall),'',...state.history.flatMap((round,i)=>['LƯỢT NHỚ TRƯỚC '+(i+1),...recallNotes(round)]),'','VẬN DỤNG',state.application||'Chưa ghi','','Ý MANG THEO',d.memory];
  const url=URL.createObjectURL(new Blob(['\uFEFF'+lines.join('\n')],{type:'text/plain;charset=utf-8'})),a=document.createElement('a');a.href=url;a.download='AI101_'+id+'_So_Tay.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
 }
 panel.addEventListener('click',event=>{
  const t=event.target.closest('[data-ar-action]');if(!t||t.disabled)return;const a=t.dataset.arAction,i=Number(t.dataset.index);
  if(a==='phase'){const n=Number(t.dataset.phase);if(n<=unlocked()){state.stage=n;state.full=false;render('.gl-panel h4');}}
  if(a==='full'){state.full=!state.full;render();}
  if(a==='reset'){resetPending=true;render('.gl-reset-confirm button');}
  if(a==='cancel-reset'){resetPending=false;render();}
  if(a==='confirm-reset'){state=defaults();resetPending=false;render('.ar-entry h4');}
  if(a==='export')exportNotes();
  if(a==='next'&&done()[state.stage]){state.stage++;render('.gl-panel h4');}
  if(a==='retry-discovery'){state.discovery[i]={};state.explored[i]=false;state.opened[i]=true;state.complete=false;state.stage=1;render();discoveries[i].gate.querySelector('button')?.focus({preventScroll:true});}
  if(a==='retry-practice'){state.practice={};state.practiceDone=false;state.complete=false;render('.gl-practice h4');}
  if(a==='recall-hint'){state.recall[i].hint=true;state.recall[i].error='';render();}
  if(a==='recall-turn'){const r=state.recall[i];r.faceBack=!r.faceBack;r.shown=true;render();panel.querySelector(`[data-ar-action="recall-turn"][data-index="${i}"]`)?.focus({preventScroll:true});}
  if(a==='recall-model'){const r=state.recall[i],cfg=d.recall[i],tried=cfg.type==='cloze'?cfg.exercise.blanks.every((_,j)=>String(r.values[j]||'').trim()):r.text.trim().length>=5;r.error=!tried&&!r.hint?'Thử nhớ hoặc xin gợi ý khi đang bí.':'';if(!r.error)r.shown=true;render();}
  if(a==='new-recall'){state.history=[...state.history,JSON.parse(JSON.stringify(state.recall))].slice(-3);state.recall=defaults().recall;state.complete=false;render('.gl-recall h4');}
  if(a==='guide'){state.guide=true;render();}
  if(a==='complete'){state.finalError=state.application.trim().length<12?'Ghi một cách áp dụng hoặc điều cần kiểm chứng cụ thể.':'';if(!state.finalError){state.complete=true;state.guide=true;}render(state.finalError?'[data-ar-application]':'.gl-complete-message');}
 });
 panel.addEventListener('input',event=>{
  const t=event.target;let index=null;
  if(t.dataset.arRecall!==undefined){index=Number(t.dataset.arRecall);state.recall[index].text=t.value;}
  if(t.dataset.arRecallBlank!==undefined){index=Number(t.dataset.index);state.recall[index].values[Number(t.dataset.arRecallBlank)]=t.value;}
  if(index!==null){const r=state.recall[index];r.shown=false;r.rating='';r.error='';state.complete=false;const row=t.closest('.gl-recall-item');row.querySelector('.gl-recall-model').hidden=true;row.querySelectorAll('[data-ar-rating]').forEach(e=>e.checked=false);row.querySelector('.gl-error').textContent='';light();}
  if(t.dataset.arRating!==undefined){const n=Number(t.dataset.arRating);if(state.recall[n].shown)state.recall[n].rating=t.value;light();}
  if(t.hasAttribute('data-ar-application')){state.application=t.value;state.complete=false;panel.querySelector('.gl-complete-message')?.setAttribute('hidden','');light();}
  save();
 });
 panel.dataset.guidedReady='true';instances.set(id,{getState:()=>JSON.parse(JSON.stringify(state)),openTools:()=>{state.full=true;render();}});render();
}
function start(){document.querySelectorAll('.lesson-panel').forEach(p=>{const d=catalogue[p.id.replace('panel-','')];if(d)init(p,d);});}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
window.AI101ActiveReading={getState:id=>instances.get(id)?.getState(),version:1};
const openSimulator=window.openLessonSimulator;
window.openLessonSimulator=button=>{const id=button.closest('.lesson-panel')?.id.replace('panel-','');instances.get(id)?.openTools();openSimulator?.(button);};
})();
