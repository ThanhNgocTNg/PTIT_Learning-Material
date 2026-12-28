(()=>{
 'use strict';
 const headings='h1,h2,h3,h4,h5,h6';
 const groups='.source-visualization [style*="grid-template-columns"],.v4-two,.v4-three,.v4-before,.presentation-pair,.session-grid,.ai-case-grid,.ai-policy-boundaries,.ai-intent-split,.ai-kb-rules';
 let queued=false;
 function splitTitle(heading){
  if(heading.dataset.parenthesisLayout||!/[（(]/.test(heading.textContent))return;
  const copy=document.createElement('span');copy.className='reading-title-copy';
  const nodes=[...heading.childNodes];
  for(const node of nodes){if(node.nodeType===1&&node.matches('svg,i,.ic'))continue;copy.append(node);}
  heading.append(copy);heading.classList.add('reading-title-parentheses');heading.dataset.parenthesisLayout='true';
  const walker=document.createTreeWalker(copy,4),texts=[];let node;
  while((node=walker.nextNode()))texts.push(node);
  let depth=0,hasText=false;
  for(const original of texts){
   const fragment=document.createDocumentFragment();let run='';
   for(const char of original.nodeValue){
    if(char==='('||char==='（'){
     if(depth===0&&hasText){if(run)fragment.append(document.createTextNode(run));run='';const br=document.createElement('br');br.className='reading-title-break';fragment.append(br);}
     depth++;
    }else if(char===')'||char==='）')depth=Math.max(0,depth-1);
    run+=char;if(char.trim())hasText=true;
   }
   if(run)fragment.append(document.createTextNode(run));original.replaceWith(fragment);
  }
 }
 function alignRows(){
  document.querySelectorAll(headings).forEach(splitTitle);
  document.querySelectorAll('[data-aligned-title]').forEach(h=>{h.style.minHeight='';delete h.dataset.alignedTitle;});
  document.querySelectorAll(groups).forEach(group=>{
   if(!group.getClientRects().length||!['grid','flex'].includes(getComputedStyle(group).display))return;
   const cards=[...group.children],titles=cards.map(card=>card.querySelector(headings));
   if(titles.length<2||titles.some(h=>!h))return;
   const rows=[];
   cards.forEach((card,i)=>{const top=card.getBoundingClientRect().top;let row=rows.find(r=>Math.abs(r.top-top)<3);if(!row){row={top,items:[]};rows.push(row);}row.items.push(titles[i]);});
   for(const row of rows){if(row.items.length<2)continue;const height=Math.ceil(Math.max(...row.items.map(h=>h.getBoundingClientRect().height)));for(const h of row.items){h.style.minHeight=height+'px';h.dataset.alignedTitle='true';}}
  });
 }
 function schedule(){if(queued)return;queued=true;requestAnimationFrame(()=>{queued=false;alignRows();});}
 function start(){
  schedule();document.fonts?.ready.then(schedule);
  window.addEventListener('resize',schedule);window.addEventListener('hashchange',schedule);document.addEventListener('toggle',schedule,true);
  new MutationObserver(records=>{if(records.some(r=>[...r.addedNodes].some(n=>n.nodeType===1&&(n.matches(headings)||n.querySelector(headings)))))schedule();}).observe(document.querySelector('main'),{subtree:true,childList:true});
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',start);else start();
})();
