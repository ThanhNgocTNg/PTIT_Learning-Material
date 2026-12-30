const COURSE = window.RC_COURSE, sessionData = window.RC_SESSIONS;
let menuTimer;
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
let lastGuideTrigger;
function openGuideImage(button){
  const dialog=document.getElementById('guide-lightbox');lastGuideTrigger=button;
  document.getElementById('guide-lightbox-title').textContent=button.closest('.instruction-guide').querySelector('figcaption>strong').textContent;
  dialog.querySelector('.guide-zoom-stage').replaceChildren(button.querySelector('.guide-image-canvas').cloneNode(true));dialog.showModal();
}
document.getElementById('guide-lightbox').addEventListener('close',()=>lastGuideTrigger?.focus({preventScroll:true}));
let definitionTrigger;
const definition=document.createElement('div');definition.id='reading-definition';definition.className='reading-definition';definition.setAttribute('role','tooltip');definition.hidden=true;document.body.appendChild(definition);
function closeDefinition(){definition.hidden=true;definitionTrigger?.removeAttribute('aria-describedby');definitionTrigger=null;}
function showDefinition(term){
  closeDefinition();definitionTrigger=term;definition.textContent=term.dataset.definition;definition.hidden=false;(term.closest('dialog[open]')||document.body).append(definition);term.setAttribute('aria-describedby',definition.id);
  const rect=term.getBoundingClientRect(),box=definition.getBoundingClientRect();definition.style.left=Math.max(12,Math.min(rect.left,innerWidth-box.width-12))+'px';definition.style.top=Math.max(12,rect.bottom+10+box.height>innerHeight?rect.top-box.height-10:rect.bottom+10)+'px';
}
document.querySelectorAll('dfn[title]').forEach(term=>{term.dataset.definition=term.title;term.removeAttribute('title');term.tabIndex=0;term.setAttribute('aria-label',term.textContent+': '+term.dataset.definition);term.addEventListener('pointerenter',()=>showDefinition(term));term.addEventListener('focus',()=>showDefinition(term));term.addEventListener('pointerleave',()=>{if(document.activeElement!==term)closeDefinition();});term.addEventListener('blur',closeDefinition);term.addEventListener('click',()=>showDefinition(term));term.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();showDefinition(term);}});});
document.addEventListener('click',e=>{if(!e.target.closest('dfn,#reading-definition'))closeDefinition();});
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeDefinition();});
window.addEventListener('resize',closeDefinition);window.addEventListener('scroll',()=>{if(definitionTrigger){const rect=definitionTrigger.getBoundingClientRect();if(rect.bottom<0||rect.top>innerHeight)closeDefinition();else showDefinition(definitionTrigger);}},{passive:true});
function scrollToTop() { window.scrollTo({top:0,behavior:reducedMotion?'auto':'smooth'}); }
function hideAllViews() { document.querySelectorAll('.course-view').forEach(v=>v.classList.remove('active-view')); }
function showView(id) { const view=document.getElementById(id); if(!view)return; closeDefinition();hideAllViews(); view.classList.add('active-view');closeSessionMenu();scrollToTop(); if(id==='view-overview'){document.title=COURSE.code+' · '+COURSE.title;history.replaceState(null,'','#overview');} }
function showSession(number) { if(!sessionData[number])return; showView('view-session-'+number); showLessonTab(number,sessionData[number][0],false); }
function showLessonTab(number,id,doScroll=true) {
  const view=document.getElementById('view-session-'+number); const panel=document.getElementById('panel-s'+number+'-l'+id); if(!view||!panel)return;
  view.querySelectorAll('.lesson-panel').forEach(p=>p.classList.toggle('hidden',p!==panel));
  view.querySelectorAll('.tab-btn').forEach(b=>{const active=b.id==='btn-s'+number+'-l'+id; ['active','bg-rikkei-red','text-white','font-black','shadow-md'].forEach(c=>b.classList.toggle(c,active)); ['bg-gray-100','text-gray-700','font-bold'].forEach(c=>b.classList.toggle(c,!active));b.setAttribute('aria-pressed',String(active));});
  document.title=COURSE.code+' · Bài '+number+'.'+id+' · '+panel.dataset.lessonTitle.replace(/^Lesson\s*\d+\s*:\s*/i,'').replace(/\.$/,'');
  history.replaceState(null,'','#s'+number+'-l'+id);if(doScroll)scrollToTop();closeSessionMenu();
}
function nextLessonInSession(n,id) { const a=sessionData[n]||[];const i=a.indexOf(String(id));if(i<a.length-1)showLessonTab(n,a[i+1]); }
function prevLessonInSession(n,id) { const a=sessionData[n]||[];const i=a.indexOf(String(id));if(i>0)showLessonTab(n,a[i-1]); }
function openSessionMenu() { clearTimeout(menuTimer);document.body.classList.add('session-menu-open');document.getElementById('sidebar')?.classList.add('session-menu-open');document.getElementById('session-menu-trigger')?.setAttribute('aria-expanded','true'); }
function closeSessionMenu() { clearTimeout(menuTimer);document.body.classList.remove('session-menu-open');document.getElementById('sidebar')?.classList.remove('session-menu-open');document.getElementById('session-menu-trigger')?.setAttribute('aria-expanded','false'); }
function scheduleSessionMenuClose() { menuTimer=setTimeout(closeSessionMenu,220); }
function toggleSessionMenu() { document.body.classList.contains('session-menu-open')?closeSessionMenu():openSessionMenu(); }
document.addEventListener('click',e=>{if(!e.target.closest('#sidebar,#session-menu-trigger'))closeSessionMenu();});
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&document.body.classList.contains('session-menu-open')){closeSessionMenu();document.getElementById('session-menu-trigger')?.focus();}});
document.addEventListener('focusin',e=>{if(!e.target.closest('#sidebar,#session-menu-trigger'))closeSessionMenu();});
window.addEventListener('scroll',()=>{document.getElementById('btn-back-to-top').hidden=window.scrollY<500;},{passive:true});
function restoreLocation() {
  const initial = window.RC_INITIAL, found = location.hash.match(/^#s(\d+)-l([\w-]+)$/);
  if (found && sessionData[found[1]]?.includes(found[2])) { showView('view-session-' + found[1]); showLessonTab(Number(found[1]), found[2], false); }
  else if (initial) { showSession(initial.number); showLessonTab(initial.number, initial.id, false); }
  else if (location.hash === '#overview') showView('view-overview');
}
window.addEventListener('hashchange', restoreLocation);
restoreLocation();
