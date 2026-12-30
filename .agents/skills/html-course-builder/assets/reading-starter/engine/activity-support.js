(()=>{
'use strict';
const E=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const N=v=>String(v??'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/gi,'d').toLowerCase().replace(/[^a-z0-9\s]/g,' ').replace(/\s+/g,' ').trim();
function grade(c,s){
 let flags;
 if(c.type==='matching')flags=c.left.map((_,i)=>Number.isInteger(s.pairs?.[i])&&s.pairs[i]===i);
 if(c.type==='sorting')flags=c.items.map((v,i)=>s.assignments?.[i]===v.answer);
 if(c.type==='timeline')flags=c.steps.map((_,i)=>s.order?.[i]===i);
 if(c.type==='contrast'||c.type==='experiment')flags=[(c.type==='contrast'?s.choice:s.prediction)===c.answer];
 if(c.type==='cloze')flags=c.blanks.map((v,i)=>[v.answer,...v.aliases||[]].some(a=>N(a)===N(s.values?.[i])));
 if(c.type==='errorhunt')flags=c.statements.map((v,i)=>Boolean(s.marks?.[i])===v.error);
 if(c.type==='calculation')flags=c.fields.map((v,i)=>String(s.values?.[i]??'').trim()!==''&&Math.abs(Number(s.values[i])-v.answer)<=v.tolerance);
 if(c.type==='redact')flags=c.segments.map((v,i)=>Boolean(s.marks?.[i])===v.sensitive);
 if(c.type==='branch')flags=[c.paths[s.path?.[0]]?.correct===true,c.paths[s.path?.[0]]?.choices[s.path?.[1]]?.correct===true];
 if(flags)return{kind:'objective',correct:flags.every(Boolean),count:flags.filter(Boolean).length,total:flags.length};
 return{kind:['flashcards','hotspots'].includes(c.type)?'exploration':'self'};
}
function solution(c){
 const list=rows=>'<ol>'+rows.map(x=>'<li>'+x+'</li>').join('')+'</ol>';
 if(c.type==='redact')return list(c.segments.map(v=>'<strong>'+(v.sensitive?'Loại: ':'Giữ: ')+'</strong>'+E(v.text)+'. '+E(v.why)));
 if(c.type==='budget')return (c.model?'<p>'+E(c.model)+'</p>':'')+'<p>'+E(c.why)+'</p>';
 if(c.type==='matching')return list(c.left.map((v,i)=>E(v)+' ↔ '+E(c.right[i])+'. '+E(c.why[i])));
 if(c.type==='sorting')return list(c.items.map(v=>E(v.text)+' → '+E(c.categories[v.answer])+'. '+E(v.why)));
 if(c.type==='timeline')return list(c.steps.map(E))+'<p>'+E(c.why)+'</p>';
 if(c.type==='contrast')return '<p><strong>'+E([c.left,c.right][c.answer].text)+'</strong></p><p>'+E(c.why)+'</p>';
 if(c.type==='cloze')return list(c.blanks.map((v,i)=>'Ô '+(i+1)+': '+E(v.answer)))+'<p>'+E(c.why)+'</p>';
 if(c.type==='errorhunt')return list(c.statements.map(v=>'<strong>'+(v.error?'Cần phản biện':'Có cơ sở')+':</strong> '+E(v.text)+'. '+E(v.why)));
 if(c.type==='builder')return list(c.fields.map(v=>'<strong>'+E(v.label)+':</strong> '+E(v.placeholder)))+'<p>'+E(c.model)+'</p>';
 if(c.type==='rewrite')return '<p><strong>Một cách sửa tham khảo:</strong> '+E(c.model)+'</p>'+list(c.checks.map(E));
 if(c.type==='branch')return list(c.paths.map(p=>'<strong>'+(p.correct?'Phù hợp':'Chưa phù hợp')+':</strong> '+E(p.label)+'. '+E(p.outcome)+'<ul>'+p.choices.map(v=>'<li>'+(v.correct?'Phù hợp: ':'Cần sửa: ')+E(v.label)+'. '+E(v.outcome)+'</li>').join('')+'</ul>'));
 if(c.type==='flashcards')return list(c.cards.map(v=>'<strong>'+E(v.front)+'</strong> '+E(v.back)));
 if(c.type==='hotspots')return list(c.parts.map(v=>'<strong>'+E(v.label)+':</strong> '+E(v.description)));
 if(c.type==='experiment')return '<p>'+E(c.options[c.answer])+'</p><p>'+E(c.why)+'</p>';
 if(c.type==='calculation')return list(c.fields.map(v=>E(v.label)+': '+v.answer.toLocaleString('vi-VN')+' '+E(v.unit)))+'<p>'+E(c.why)+'</p>';
 return '<p>'+E(c.why||c.model||c.hint)+'</p>';
}
function help(c){
 const steps={budget:'Dùng + và − để chia đúng tổng số lượt đã cho. Quan sát nhóm chưa có lượt và giải thích phạm vi bạn đã kiểm.',redact:'Bấm từng đoạn cần loại khỏi bản gửi; bấm lại để giữ. Giữ đủ yêu cầu công việc và mã giả định, không giữ thông tin liên hệ hay xác thực không cần thiết.',matching:'Chọn một mục bên trái, rồi chọn mục tương ứng bên phải. Dùng “Gỡ cặp” để bỏ một mối nối; có thể nối lại trước khi kiểm tra.',sorting:'Chọn thẻ rồi chọn nhóm. Nếu đặt nhầm, bấm Gỡ trên thẻ trong nhóm và chọn lại.',timeline:'Dùng Lên/Xuống để đổi vị trí từng bước. Đọc trình tự từ trên xuống rồi bấm kiểm tra.',cloze:'Nhập vào tất cả ô trống. Có thể viết có hoặc không dấu theo các biến thể được chấp nhận, rồi kiểm tra.',errorhunt:'Bấm để đánh dấu các câu cần phản biện; bấm lại để bỏ đánh dấu. Sau đó kiểm tra cả câu đã chọn và chưa chọn.',branch:'Chọn hướng xử lý đầu tiên, đọc tình huống xuất hiện và chọn quyết định tiếp theo. Có thể đổi nhánh trước khi nộp.',contrast:'Đọc tiêu chí và hai phương án, chọn một phương án rồi kiểm tra.',experiment:'Chọn dự đoán trước, kéo thanh trượt để quan sát kết quả theo giả định của hoạt động rồi kiểm tra dự đoán.',rewrite:'Sửa bản nháp trong ô nhập, lưu để xem mẫu tham khảo và tự đánh giá theo tiêu chí.',builder:'Điền từng trường theo yêu cầu; lưu để mở tiêu chí tự đối chiếu. Điền đủ không tự được chấm đúng.',flashcards:'Tự nhớ trước khi lật từng thẻ. Sau khi xem đủ, bấm ghi nhận và tự đánh giá mức nhớ.',hotspots:'Bấm từng thành phần để đọc vai trò, rồi bấm ghi nhận sau khi xem đủ.'};
 return '<p>'+E(steps[c.type]||'Thực hiện yêu cầu, rồi kiểm tra và đối chiếu kết quả.')+'</p><p><strong>Điểm cần chú ý:</strong> '+E(c.hint)+'</p><details class="dv-worked"><summary>Xem cách làm tham khảo</summary>'+solution(c)+'</details>';
}
function verdict(c,s){
 const g=grade(c,s);
 if(s.result?.helped)return '<p class="dv-verdict dv-neutral">Đã xem hướng dẫn ở lượt trước · Chưa chấm câu trả lời hiện tại.</p>';
 if(g.kind==='objective')return '<p class="dv-verdict '+(g.correct?'dv-correct':'dv-incorrect')+'"><strong>'+(g.correct?'Đúng':'Chưa đúng')+'</strong> · '+g.count+'/'+g.total+' '+(c.type==='timeline'?'vị trí đúng.':'ý đúng.')+(g.correct?' Xem lý do bên dưới.':' Xem từng ý cần sửa, rồi thử lại.')+'</p>';
 return '<p class="dv-verdict dv-neutral">'+(g.kind==='self'?'Đã lưu · Bài trả lời mở cần tự đối chiếu theo mẫu và tiêu chí bên dưới.':'Đã xem đủ nội dung · Tự đánh giá sau khi đối chiếu; thao tác mở thẻ không được chấm đúng/sai.')+'</p>';
}
function criteria(c){if(!['flashcards','hotspots'].includes(c.type))return '';return '<p><strong>Tự đối chiếu:</strong> '+(c.type==='flashcards'?'Thử nói lại câu trả lời khi chưa nhìn mặt sau; việc lật đủ thẻ chưa chứng minh đã nhớ.':'Thử giải thích vai trò của từng thành phần và nêu một cách phân biệt chúng; việc mở đủ các mục chưa chứng minh đã hiểu.')+'</p><details><summary>Xem các ý cần nhớ</summary>'+solution(c)+'</details>';}
function answerLines(c,s={}){
 if(c.type==='matching')return c.left.map((v,i)=>v+' ↔ '+(c.right[s.pairs?.[i]]||'Chưa nối'));
 if(c.type==='sorting')return c.items.map((v,i)=>v.text+' → '+(c.categories[s.assignments?.[i]]||'Chưa xếp'));
 if(c.type==='timeline')return(s.order||c.initial).map((n,i)=>(i+1)+'. '+c.steps[n]);
 if(c.type==='cloze')return c.blanks.map((_,i)=>'Ô '+(i+1)+': '+(s.values?.[i]||'Chưa ghi'));
 if(c.type==='rewrite')return[s.text||c.initial];
 if(c.type==='builder')return c.fields.map((v,i)=>v.label+': '+(s.values?.[i]||'Chưa ghi'));
 if(c.type==='contrast')return['Đã chọn: '+([c.left,c.right][s.choice]?.text||'Chưa chọn')];
 if(c.type==='errorhunt')return c.statements.map((v,i)=>(s.marks?.[i]?'Đánh dấu: ':'Không đánh dấu: ')+v.text);
 if(c.type==='redact')return c.segments.map((v,i)=>(s.marks?.[i]?'Loại: ':'Giữ: ')+v.text);
 if(c.type==='budget')return c.groups.map((v,i)=>v+': '+(s.values?.[i]||0)+' lượt');
 if(c.type==='branch'){const p=c.paths[s.path?.[0]];return['Hướng xử lý: '+(p?.label||'Chưa chọn'),'Quyết định tiếp: '+(p?.choices[s.path?.[1]]?.label||'Chưa chọn')];}
 if(c.type==='flashcards')return c.cards.map((v,i)=>v.front+': '+(s.seen?.[i]?'Đã lật':'Chưa lật'));
 if(c.type==='hotspots')return c.parts.map((v,i)=>v.label+': '+(s.seen?.[i]?'Đã mở':'Chưa mở'));
 return[];
}
window.RCActivitySupport={grade,solution,help,verdict,criteria,answerLines};
})();
