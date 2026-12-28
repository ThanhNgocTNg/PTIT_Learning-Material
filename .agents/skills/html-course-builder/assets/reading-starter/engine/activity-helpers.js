// Hàm khai báo hoạt động cho activities.js. Tham số cuối luôn là gợi ý riêng của câu hỏi.
const make = (type, title, hint, fields) => ({type, title, question: '', hint, ...fields});
module.exports = {
  // Mục chỉ đọc, không gắn câu hỏi đối chiếu.
  reading: () => ({type: 'reading'}),
  // rows: [nội dung thẻ, chỉ số nhóm đúng, lý do]
  sorting: (title, categories, rows, hint) => make('sorting', title, hint, {categories, items: rows.map(([text, answer, why]) => ({text, answer, why}))}),
  // rows: [ý trái, ý phải tương ứng, lý do]
  matching: (title, rows, hint) => make('matching', title, hint, {left: rows.map(r => r[0]), right: rows.map(r => r[1]), why: rows.map(r => r[2]), rightOrder: rows.map((_, i) => (i + 1) % rows.length)}),
  // steps viết theo thứ tự đúng; người học nhận thứ tự đã đảo
  timeline: (title, steps, why, hint) => make('timeline', title, hint, {steps, initial: steps.map((_, i) => (i + 1) % steps.length), why}),
  // rows: [phát biểu, true nếu phát biểu sai, lý do]
  errorhunt: (title, rows, hint) => make('errorhunt', title, hint, {statements: rows.map(([text, error, why]) => ({text, error, why}))}),
  // sentence chứa [[0]], [[1]]...; blanks: [đáp án, cách viết khác được chấp nhận...]
  cloze: (title, sentence, blanks, why, hint) => make('cloze', title, hint, {sentence, blanks: blanks.map(([answer, ...aliases]) => ({answer, aliases})), why}),
  // question nêu rõ tiêu chí so sánh; answer là 0 hoặc 1
  contrast: (title, question, a, b, answer, why, hint) => ({...make('contrast', title, hint, {left: {label: 'Phương án A', text: a}, right: {label: 'Phương án B', text: b}, answer, why}), question}),
  // fields: [nhãn, đơn vị, đáp án, sai số chấp nhận]
  calculation: (title, question, fields, why, hint) => ({...make('calculation', title, hint, {fields: fields.map(([label, unit, answer, tolerance = 0]) => ({label, unit, answer, tolerance})), why}), question}),
  // segments: [đoạn, true nếu cần loại, lý do]
  redact: (title, segments, hint) => make('redact', title, hint, {segments: segments.map(([text, sensitive, why]) => ({text, sensitive, why}))}),
  // groups: tên nhóm; total: số lượt được chia
  budget: (title, groups, total, model, why, hint) => make('budget', title, hint, {groups, total, model, why}),
  // paths: [lựa chọn, đúng/sai, kết quả, câu hỏi tiếp, [[lựa chọn, đúng/sai, kết quả]...]]
  branch: (title, context, paths, hint) => make('branch', title, hint, {context, paths: paths.map(([label, correct, outcome, question, choices]) => ({label, correct, outcome, question, choices: choices.map(([l, ok, o]) => ({label: l, correct: ok, outcome: o}))}))}),
  // Hoạt động mở: có mẫu tham khảo và tiêu chí, người học tự đối chiếu, không chấm Đúng/Sai
  rewrite: (title, initial, model, checks, hint) => make('rewrite', title, hint, {initial, model, checks}),
  builder: (title, fields, model, hint) => make('builder', title, hint, {fields: fields.map(([label, placeholder]) => ({label, placeholder})), model}),
  flashcards: (title, cards, hint) => make('flashcards', title, hint, {cards: cards.map(([front, back]) => ({front, back}))}),
  hotspots: (title, parts, hint) => make('hotspots', title, hint, {layout: 'roles', parts: parts.map(([label, description]) => ({label, description}))}),
  // range: {min,max,step,value,unit}; bands: [{max,label,text}] sắp xếp tăng dần
  experiment: (title, prediction, options, answer, range, bands, why, hint) => make('experiment', title, hint, {prediction, options, answer, range, bands, why})
};
