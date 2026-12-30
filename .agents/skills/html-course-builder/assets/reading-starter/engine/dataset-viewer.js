/* Full source file viewer; entirely local, no upload or network request. */
(()=>{
 'use strict';
 const files=window.RC_FILES||{},E=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
 const norm=s=>String(s).normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase();
 const dialog=document.createElement('dialog');dialog.className='reading-file-dialog';dialog.setAttribute('aria-labelledby','reading-file-title');
 dialog.innerHTML='<header class="reading-file-header"><div><span>TỆP DỮ LIỆU BÀI HỌC</span><h2 id="reading-file-title"></h2><p class="reading-file-meta"></p></div><button type="button" data-file-close aria-label="Đóng nội dung tệp">Đóng ×</button></header><div class="reading-file-body"></div>';
 document.body.append(dialog);const body=dialog.querySelector('.reading-file-body');let current,trigger,page=0,size=25,query='',indices=[];
 function renderRows(){
  const f=files[current],q=norm(query.trim());indices=f.rows.map((_,i)=>i).filter(i=>!q||norm(f.rows[i].join(' ')).includes(q));
  const limit=size===0?Math.max(1,indices.length):size,max=Math.max(0,Math.ceil(indices.length/limit)-1);page=Math.min(page,max);
  const slice=indices.slice(page*limit,(page+1)*limit);
  const table=body.querySelector('.reading-file-table');table.innerHTML='<thead><tr><th scope="col">Dòng</th>'+f.headers.map(h=>'<th scope="col">'+E(h)+'</th>').join('')+'</tr></thead><tbody>'+slice.map(i=>'<tr><th scope="row">'+(i+1)+'</th>'+f.rows[i].map(cell=>'<td>'+E(cell)+'</td>').join('')+'</tr>').join('')+'</tbody>';
  const status=body.querySelector('.reading-file-status');status.textContent=indices.length?`${page*limit+1}–${Math.min((page+1)*limit,indices.length)} / ${indices.length} dòng${q?' khớp tìm kiếm':''} · Tổng tệp: ${f.rows.length} dòng`:'Không có dòng khớp tìm kiếm. Tổng tệp: '+f.rows.length+' dòng';
  body.querySelector('[data-file-prev]').disabled=page===0;body.querySelector('[data-file-next]').disabled=page>=max;
  body.querySelector('.reading-file-empty').hidden=indices.length>0;
 }
 function show(name,sourceTrigger){
  const f=files[name];if(!f)return;if(sourceTrigger)trigger=sourceTrigger;current=name;page=0;size=25;query='';
  dialog.querySelector('h2').textContent=name;
  dialog.querySelector('.reading-file-meta').textContent=f.kind==='csv'?`${f.rows.length} dòng dữ liệu · ${f.headers.length} cột · CSV UTF-8`:f.kind==='example'?'Tên tệp minh họa trong bài đọc':'Tài liệu Markdown · Bản nháp nguồn';
  const notice=f.kind==='example'?f.note:f.disclosure;
  const supporting=(f.supporting||[]).filter(n=>files[n]).map(n=>`<button type="button" class="reading-file-related" data-file-related="${E(n)}">${E(n)}</button>`).join('');
  body.innerHTML=`${supporting?`<details class="reading-file-dictionary"><summary>Tệp hỗ trợ cùng buổi</summary><div class="reading-file-actions">${supporting}</div></details>`:''}<p class="reading-file-disclosure">${E(notice)}</p>${f.kind==='example'?`<p>Tài liệu nguồn hiện có:</p><button type="button" class="reading-file-related" data-file-related="${E(f.related)}">Xem ${E(f.related)}</button>`:`<div class="reading-file-actions"><a class="reading-file-download" href="${f.download}" download="${E(name)}">Tải tệp</a><span>${E(f.source)}</span></div>${f.kind==='csv'?'<div class="reading-file-filters"><label for="reading-file-search">Tìm trong tất cả các cột<input id="reading-file-search" type="search" placeholder="Nhập mã ca hoặc nội dung…" autocomplete="off"></label><label for="reading-file-size">Số dòng mỗi trang<select id="reading-file-size"><option value="10">10 dòng</option><option value="25" selected>25 dòng</option><option value="50">50 dòng</option><option value="0">Tất cả</option></select></label></div><p class="reading-file-tip">Giữ nguyên dữ liệu và tên cột từ bộ nguồn cập nhật. Cuộn ngang để xem các cột còn lại.</p><div class="reading-file-scroll" tabindex="0" role="region" aria-label="Bảng dữ liệu tệp, có thể cuộn ngang và dọc"><table class="reading-file-table"></table><p class="reading-file-empty" hidden>Thử từ khóa khác hoặc xóa nội dung tìm kiếm.</p></div><div class="reading-file-pager"><p class="reading-file-status" role="status" aria-live="polite"></p><div><button type="button" data-file-prev>Trang trước</button><button type="button" data-file-next>Trang sau</button></div></div><details class="reading-file-dictionary"><summary>Giải thích cấu trúc dữ liệu · Tài liệu nguồn</summary><pre></pre></details>':'<pre class="reading-file-text"></pre>'}`}`;
  if(f.kind==='csv'){body.querySelector('.reading-file-dictionary pre').textContent=f.dictionary;renderRows();}
  if(f.kind==='markdown')body.querySelector('.reading-file-text').textContent=f.text;
  if(!dialog.open)dialog.showModal();dialog.querySelector('[data-file-close]').focus({preventScroll:true});body.scrollTop=0;
 }
 document.addEventListener('click',event=>{const button=event.target.closest('[data-reading-file]');if(button)show(button.dataset.readingFile,button);});
 dialog.addEventListener('click',event=>{
  if(event.target.closest('[data-file-close]'))dialog.close();
  if(event.target.closest('[data-file-related]'))show(event.target.closest('[data-file-related]').dataset.fileRelated);
  if(event.target.closest('[data-file-prev]')){page--;renderRows();body.querySelector('.reading-file-scroll').scrollTop=0;}
  if(event.target.closest('[data-file-next]')){page++;renderRows();body.querySelector('.reading-file-scroll').scrollTop=0;}
 });
 dialog.addEventListener('input',event=>{if(event.target.id==='reading-file-search'){query=event.target.value;page=0;renderRows();}});
 dialog.addEventListener('change',event=>{if(event.target.id==='reading-file-size'){size=Number(event.target.value);page=0;renderRows();}});
 dialog.addEventListener('keydown',event=>{if(event.key==='Escape'){event.preventDefault();event.stopPropagation();dialog.close();}});
 dialog.addEventListener('close',()=>{trigger?.focus({preventScroll:true});});
})();
