function escapeHtml(value) {
  return String(value || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#039;');
}

function escapeAttribute(value) {
  return escapeHtml(value).replace(/`/g, '&#096;');
}

function wrapLessonSections(items) {
  const tones = ['tone-blue', 'tone-green', 'tone-amber', 'tone-violet', 'tone-red', 'tone-slate'];
  const wrapped = [];
  let currentSection = null;
  let sectionIndex = 0;

  const wrapSubsections = (sectionItems) => {
    const grouped = [];
    let currentSubsection = null;

    const flushSubsection = () => {
      if (!currentSubsection) return;
      grouped.push(`<section class="lesson-subsection-frame">${currentSubsection.join('\n')}</section>`);
      currentSubsection = null;
    };

    sectionItems.forEach(item => {
      if (/^<h3\b[^>]*>\s*\d+\.\d+/i.test(item)) {
        flushSubsection();
        currentSubsection = [item];
        return;
      }
      if (currentSubsection) {
        currentSubsection.push(item);
      } else {
        grouped.push(item);
      }
    });
    flushSubsection();
    return grouped;
  };

  const flushSection = () => {
    if (!currentSection) return;
    const isNoteSection = /Lưu ý|Cạm bẫy|Nguyên tắc|Sai lầm/i.test(currentSection[0]);
    const heading = currentSection[0];
    const tone = /Mục tiêu/i.test(heading) ? 'tone-blue' : /Kết nối/i.test(heading) ? 'tone-green' : isNoteSection ? 'tone-amber' : /Tổng kết/i.test(heading) ? 'tone-violet' : /Tài liệu tham khảo/i.test(heading) ? 'tone-red' : /Lý Thuyết|Lý thuyết|Kiến Thức|Kiến thức|Khung |Thiết Kế Data/i.test(heading) ? 'tone-green' : 'tone-blue';
    const sectionContent = wrapSubsections(currentSection);
    wrapped.push(`<section class="lesson-section-card sel-section-frame ${tone}${isNoteSection ? ' is-note-section' : ''}${/Tổng kết/i.test(heading)?' is-summary-section':''}">${sectionContent.join('\n')}</section>`);
    currentSection = null;
    sectionIndex += 1;
  };

  items.forEach(item => {
    if (/^<h2\b/i.test(item)) {
      flushSection();
      currentSection = [item];
      return;
    }
    if (currentSection) {
      currentSection.push(item);
    } else {
      wrapped.push(item);
    }
  });
  flushSection();
  return wrapped;
}

function lessonIcon(type) {
  if (type === 'Thực hành') return 'ph-pencil-simple-line';
  if (type === 'Đánh giá') return 'ph-exam';
  return 'ph-book-open';
}

function createSidebar(sessions) {
  return sessions.map(session => `
    <button onclick="showSession(${session.number})" class="sidebar-sec-btn w-full text-left p-3 rounded-2xl hover:bg-rikkei-red/10 hover:text-rikkei-red font-bold text-xs flex items-center gap-3 text-gray-700 dark:text-gray-300 transition group">
      <span class="w-6 h-6 rounded-lg bg-gray-100 dark:bg-gray-700 group-hover:bg-rikkei-red group-hover:text-white text-[11px] font-black flex items-center justify-center shrink-0 transition">${String(session.number).padStart(2, '0')}</span>
      <span class="line-clamp-2 leading-snug">${escapeHtml(session.title)}</span>
    </button>`).join('');
}

function createSessionView(session) {
  const tabs = session.lessons.map((lesson, index) => {
    const tabLabel = lesson.shortLabel || (lesson.type === 'Bài đọc' ? `Bài đọc ${index + 1}` : lesson.type);
    return `<button id="btn-s${session.number}-l${lesson.id}" aria-pressed="${index===0}" onclick="showLessonTab(${session.number}, '${lesson.id}', true)" class="tab-btn flex-1 justify-center px-4 py-2.5 rounded-2xl text-xs sm:text-sm flex items-center gap-2 transition cursor-pointer ${index === 0 ? 'active bg-rikkei-red text-white font-black shadow-md' : 'bg-gray-100 dark:bg-slate-800 text-gray-700 dark:text-slate-200 font-bold'}"><i class="ph-bold ${lessonIcon(lesson.type)} ${index === 0 ? 'text-white' : 'text-rikkei-red'}"></i><span>${escapeHtml(tabLabel)}</span></button>`;
  }).join('');
  const panels = session.lessons.map((lesson, index) => `
    <article id="panel-s${session.number}-l${lesson.id}" data-lesson-title="${escapeAttribute(lesson.title)}" data-lesson-meta="${lesson.type} • Session ${String(session.number).padStart(2, '0')}" class="lesson-panel ${index ? 'hidden' : ''} space-y-8 animate-fade bg-white dark:bg-gray-800 p-6 sm:p-8 rounded-3xl border border-gray-200 dark:border-gray-700 shadow-xs">
      <div class="border-b border-gray-100 dark:border-gray-700 pb-5 space-y-2">
        <div class="flex items-center justify-between flex-wrap gap-2"><span class="bg-rikkei-light text-rikkei-darkred dark:bg-red-950/60 dark:text-red-300 font-black text-xs px-3.5 py-1 rounded-full uppercase tracking-wider">${escapeHtml(lesson.type)} • Session ${String(session.number).padStart(2, '0')}</span><span class="text-xs font-bold text-gray-500 dark:text-gray-400"><i class="ph-bold ph-sparkle text-rikkei-red"></i> ${escapeHtml(session.courseCode)}</span></div>
        <h3 class="font-heading font-black text-xl sm:text-2xl text-gray-900 dark:text-white">${escapeHtml(lesson.title)}</h3>
      </div>
      <div class="prose">${lesson.content}</div>
    </article>`).join('');
  return `
    <div id="view-session-${session.number}" class="course-view space-y-8 animate-fade">
      <section class="session-header bg-white dark:bg-gray-800 p-6 sm:p-8 rounded-3xl border border-gray-200 dark:border-gray-700 shadow-xs space-y-4">
        <div class="flex items-center justify-between flex-wrap gap-3 border-b border-gray-100 dark:border-gray-700 pb-4"><span class="bg-rikkei-red text-white font-black text-xs px-3.5 py-1.5 rounded-full uppercase tracking-wider">SESSION ${String(session.number).padStart(2, '0')} • NỘI DUNG CHUYÊN SÂU</span><button onclick="showView('view-overview')" class="course-return">← Danh sách Session</button></div>
        <h2 class="font-heading font-black text-xl sm:text-2xl md:text-3xl text-gray-900 dark:text-white leading-tight">${escapeHtml(session.title)}</h2>
        <p class="text-xs sm:text-sm text-gray-600 dark:text-gray-300 leading-relaxed">Học qua bài đọc, tình huống doanh nghiệp và hoạt động ứng dụng.</p>
        <div class="flex items-center gap-2 flex-wrap pt-3 border-t border-gray-100 dark:border-gray-700">${tabs}</div>
      </section>
      ${panels}
    </div>`;
}

