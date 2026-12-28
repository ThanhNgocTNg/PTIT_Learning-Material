(()=>{
'use strict';
const COURSE=window.RC_COURSE,catalogue=window.RC_ACTIVE||{},instances=new Map();
const E=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const B=(a,t)=>`<button type="button" class="gl-button gl-quiet" data-ar-action="${a}">${t}</button>`;
function init(panel,d){
 const id=panel.id.replace('panel-',''),key=COURSE.code+':active-reading:v1:'+id,prefix='ar-'+id,prose=panel.querySelector(':scope>.prose');
 const theory=[...prose.querySelectorAll(':scope>.lesson-section-card')].find(s=>/^\s*3\./.test(s.querySelector('h2')?.textContent||''));
 const frames=[...theory.querySelectorAll(':scope>.lesson-subsection-frame')];if(frames.length!==d.discoveries.length)throw Error('Reading coverage mismatch '+id);
 let state={entry:{},entryDone:false,discovery:frames.map(()=>({})),explored:frames.map(()=>false),readingExpanded:frames.map(()=>true)},storage=true;
 try{const raw=JSON.parse(localStorage.getItem(key)||'null');if(raw&&typeof raw==='object')state={...state,...raw,readingExpanded:frames.map((_,i)=>raw.readingExpanded?.[i]??raw.opened?.[i]??true)};}catch(_){storage=false;}
 state.entry=state.entry&&typeof state.entry==='object'?state.entry:{};
 state.discovery=frames.map((_,i)=>state.discovery?.[i]&&typeof state.discovery[i]==='object'?state.discovery[i]:{});
 state.entryDone=!!state.entryDone&&!state.entry.result?.helped;
 state.explored=frames.map((_,i)=>d.discoveries[i].type!=='reading'&&state.explored?.[i]===true&&!state.discovery[i].result?.helped);
 const chrome=document.createElement('div');chrome.className='gl-shell ar-shell';
 chrome.innerHTML=`<details class="reading-utilities"><summary>Công cụ bài đọc</summary><div class="gl-tools"><button type="button" class="gl-button gl-quiet" data-reading-workspace>Mở rộng vùng đọc</button>${B('full','Thu gọn các mục')+B('export','Tải ghi chú')}</div><p class="gl-storage" role="status"></p></details><section class="gl-panel ar-entry"><p class="gl-kicker">Mở đầu</p><h4 tabindex="-1">${E(d.entry.title)}</h4><aside class="opening-brief" aria-label="Yêu cầu hoạt động mở đầu"><div class="opening-purpose"><strong>Mục đích hoạt động</strong><p>${E(d.entry.brief.purpose)}</p></div><p class="opening-context">${E(d.entry.brief.context)}</p><strong>Bạn cần làm gì?</strong><ol>${d.entry.brief.steps.map(x=>'<li>'+E(x)+'</li>').join('')}</ol><p class="opening-deliverable"><b>Cần ghi lại:</b> ${E(d.entry.brief.deliverable)}</p><p class="opening-followup"><strong>Sau khi đọc:</strong> ${E(d.entry.brief.followUp)}</p></aside><div class="ar-entry-host"></div><p class="ar-entry-status" role="status" aria-live="polite"></p></section><section class="gl-panel gl-discovery-intro"><p class="gl-kicker">Nội dung</p><h4 tabindex="-1">Nội dung bài đọc</h4><p>Đọc phần giải thích và xem ảnh trong từng mục. Mở “Đối chiếu nội dung” khi muốn thử câu hỏi ngắn rồi kiểm tra cách hiểu của mình.</p></section>`;
 prose.classList.add('gl-source');prose.before(chrome);
 function save(){try{localStorage.setItem(key,JSON.stringify(state));}catch(_){storage=false;}
  chrome.querySelector('.gl-storage').textContent=storage?'Ghi chú được lưu trên trình duyệt này. Tải xuống để mang theo.':'Trình duyệt chưa lưu được; hãy tải ghi chú trước khi đóng trang.';
  chrome.querySelector('.ar-entry-status').textContent=state.entryDone?(storage?'Đã lưu câu trả lời. Bạn có thể đọc tiếp và quay lại đối chiếu với nội dung bài.':'Đã giữ câu trả lời trong phiên này. Hãy tải ghi chú trước khi đóng trang.'):'';
 }
 const entryEngine=RCDiscovery.create({config:d.entry,prefix:prefix+'-entry',read:()=>state.entry,save,complete:()=>{state.entryDone=true;save();}});
 entryEngine.render();chrome.querySelector('.ar-entry-host').append(entryEngine.element);
 const discoveries=frames.map((frame,i)=>{
  const cfg=d.discoveries[i],detail=document.createElement('details');detail.className='lesson-subsection-frame gl-discovery';detail.dataset.discovery=i;detail.open=state.readingExpanded[i];
  const summary=document.createElement('summary'),mark=document.createElement('span'),label=document.createElement('span');mark.className='gl-discovery-mark';mark.textContent=String(i+1).padStart(2,'0');label.className='gl-discovery-label';label.textContent=cfg.type==='reading'?'Bài đọc & ảnh hướng dẫn':RCDiscovery.names[cfg.type];
  summary.append(mark,frame.querySelector(':scope>h3'),label);
  const body=document.createElement('div');body.className='gl-discovery-body';body.tabIndex=-1;
  if(d.sourceNotes?.[i]){const note=document.createElement('aside');note.className='gl-source-note';note.textContent=d.sourceNotes[i];body.append(note);}
  body.append(...frame.childNodes);let engine=null;
  if(cfg.type!=='reading'){
   const activity=document.createElement('details');activity.className='reading-concept-check';const title=document.createElement('summary');title.textContent='Đối chiếu nội dung';activity.append(title);
   engine=RCDiscovery.create({config:cfg,prefix:prefix+'-d'+i,read:()=>state.discovery[i],save,complete:()=>{state.explored[i]=true;save();}});engine.render();activity.append(engine.element);body.append(activity);
  }
  detail.append(summary,body);frame.replaceWith(detail);detail.addEventListener('toggle',()=>{state.readingExpanded[i]=detail.open;save();});return{detail,engine};
 });
 panel.dataset.guidedReady='true';panel.dataset.activeStage='reading';
 panel.addEventListener('ai-activity-edited',event=>{const frame=event.target.closest('.gl-discovery');if(frame)state.explored[Number(frame.dataset.discovery)]=false;else state.entryDone=false;save();});
 panel.addEventListener('click',event=>{
  const target=event.target.closest('[data-ar-action]');if(!target)return;
  if(target.dataset.arAction==='full'){const open=discoveries.some(x=>!x.detail.open);discoveries.forEach(x=>x.detail.open=open);state.readingExpanded=frames.map(()=>open);target.textContent=open?'Thu gọn các mục':'Mở tất cả mục';save();}
  if(target.dataset.arAction==='export'){
   const lines=[COURSE.code+' — '+panel.dataset.lessonTitle,'GHI CHÚ BÀI ĐỌC','','MỞ ĐẦU',entryEngine.describe(),'','NỘI DUNG',...discoveries.flatMap((x,i)=>[d.discoveries[i].sourceHeading,x.engine?.describe()||'Bài đọc và ảnh hướng dẫn'])];
   const url=URL.createObjectURL(new Blob(['\uFEFF'+lines.join('\n')],{type:'text/plain;charset=utf-8'})),a=document.createElement('a');a.href=url;a.download=COURSE.code+'_'+id+'_Ghi_Chu.txt';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
  }
 });
 instances.set(id,{getState:()=>JSON.parse(JSON.stringify(state))});save();
}
const start=()=>document.querySelectorAll('.lesson-panel').forEach(p=>{const d=catalogue[p.id.replace('panel-','')];if(d)init(p,d);});
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
window.RCActiveReading={getState:id=>instances.get(id)?.getState(),version:3};
})();
