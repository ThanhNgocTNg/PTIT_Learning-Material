(() => {
  'use strict';
  const COURSE = window.RC_COURSE;
  const icon = name => '<svg class="ic" aria-hidden="true"><use href="#i-' + name + '"></use></svg>';
  const create = (tag, cls, text) => {
    const el = document.createElement(tag);
    if (cls) el.className = cls;
    if (text !== undefined) el.textContent = text;
    return el;
  };
  function start() {
    document.querySelectorAll('.lesson-panel[data-guided-ready]').forEach(panel => {
      const key = panel.id.replace('panel-', ''), data = window.RC_ACTIVE[key];
      const numbers = key.match(/s(\d+)-l(.+)/), prefix = panel.id + '-';
      const lessonTitle = panel.dataset.lessonTitle.replace(/^Lesson\s*\d+\s*:\s*/i, '').replace(/\.$/, '');
      const sessionTitle = panel.closest('.course-view').querySelector('.session-header > h2').textContent;
      const content = create('div', 'reading-content');
      content.append(...panel.childNodes);
      const oldTitle = content.querySelector(':scope > div:first-child');
      oldTitle.classList.add('reading-legacy-title');
      const chrome = content.querySelector('.ar-shell'), prose = content.querySelector('.prose');
      const sections = [...prose.querySelectorAll(':scope > .lesson-section-card')], sourceTargets = [];
      sections.forEach((section, index) => {
        const heading = section.querySelector(':scope > h2');
        section.dataset.sourceSectionNumber = heading.textContent.match(/^\s*(\d+)/)?.[1] || '';
        section.id = prefix + 'section-' + index; section.classList.add('sec');
        if (index % 2 === 1) section.classList.add('soft');
        const wrap = create('div', 'wrap'), head = create('div', 'sec-head');
        const num = create('span', 'sec-num', String(index + 1).padStart(2, '0')); num.setAttribute('aria-hidden', 'true');
        head.append(num, create('p', 'kicker', 'Phần ' + (index + 1)), heading);
        wrap.append(head, ...section.childNodes); section.append(wrap); section.tabIndex = -1;
        sourceTargets.push({target: section, title: heading.textContent, children: [...section.querySelectorAll('.gl-discovery')].map((detail, i) => {
          detail.id = prefix + 'section-' + index + '-sub-' + i; detail.tabIndex = -1;
          return {target: detail, title: detail.querySelector('summary h3').textContent};
        })});
      });
      prose.querySelectorAll('p,li').forEach(paragraph => {
        if (paragraph.closest('summary,button,label,figcaption,td,th,.ai-case,.gl-source-note,.dv-engine,.dv-source-feedback,.gl-discovery-gate,.instruction-guide,.tool-reference,.tool-walkthrough')) return;
        paragraph.classList.add(paragraph.tagName === 'LI' ? 'theory-list-item' : 'theory-paragraph');
        // Source visuals can contain inline alignment rules; apply the requested
        // reading alignment explicitly, including those nested theory paragraphs.
        paragraph.style.setProperty('text-align', 'justify', 'important');
        paragraph.style.setProperty('text-align-last', 'left', 'important');
      });
      const hero = create('header', 'hero'); hero.id = prefix + 'top';
      const heroIn = create('div', 'hero-in'), intro = create('div'), eyebrow = create('span', 'eyebrow');
      eyebrow.innerHTML = icon('book'); eyebrow.append(document.createTextNode('Bài đọc · Mục ' + numbers[1] + '.' + numbers[2]));
      const title = create('h1', '', lessonTitle); if (lessonTitle.length > 45) title.classList.add('long-title');
      panel.dataset.readingTitle=COURSE.code+' · Bài '+numbers[1]+'.'+numbers[2]+' · '+lessonTitle;
      const subtitle = create('p', 'sub');
      subtitle.append(document.createTextNode(COURSE.code+' · '+COURSE.title), document.createElement('br'), document.createTextNode('Bài '+numbers[1]+'.'+numbers[2]+' · '+lessonTitle));
      const facts = create('div', 'facts'), activityCount = 1 + data.discoveries.filter(c=>c.type!=='reading').length;
      const readingMinutes = Math.max(1, Math.ceil(prose.textContent.trim().split(/\s+/).length / 200));
      [[readingMinutes + ' phút đọc ước tính', 'clock'], [sections.length + ' phần', 'layers'], [activityCount + ' hoạt động tương tác', 'touch']].forEach(([label, name]) => {
        const chip = create('span'); chip.innerHTML = icon(name); chip.append(document.createTextNode(label)); facts.append(chip);
      });
      const begin = create('a', 'btn', 'Bắt đầu đọc'); begin.href = '#' + prefix + 'mo-dau'; begin.insertAdjacentHTML('beforeend', icon('down'));
      const art = create('div', 'hero-art'); art.setAttribute('aria-hidden', 'true'); art.append(document.querySelector('#reference-cover-art').content.cloneNode(true));
      intro.append(eyebrow, title, create('div', 'bar'), subtitle, facts, begin); heroIn.append(intro, art); hero.append(heroIn); content.prepend(hero);

      const rail = create('aside', 'rail reading-toc'); rail.setAttribute('aria-label', 'Mục lục bài đọc');
      const logo = document.querySelector('#course-brand .rikkei-wordmark').cloneNode(true), brand = create('div', 'logo'); brand.append(logo);
      const code = create('span', 'code'); code.innerHTML = icon('book'); code.append(document.createTextNode(COURSE.code + ' · Mục ' + numbers[1] + '.' + numbers[2]));
      const ringBox = create('div', 'ring-box');
      ringBox.innerHTML = '<svg class="ring" viewBox="0 0 54 54" aria-hidden="true"><circle class="bg" cx="27" cy="27" r="22"></circle><circle class="fg" cx="27" cy="27" r="22" stroke-dasharray="138.2" stroke-dashoffset="138.2"></circle></svg><div><b class="reading-percent">0%</b><small>đã đọc</small></div>';
      const toc = create('ul', 'toc'); toc.setAttribute('aria-label', 'Mục lục nội dung'); const navigation = [];
      function addLink(title, target, list, action, sub = false) {
        const li = create('li'), a = create('a');
        if (!sub) { const dot = create('span', 'dot'); dot.innerHTML = icon('check'); a.append(dot); }
        a.append(create('span', '', title)); a.href = '#' + target;
        a.addEventListener('click', event => { event.preventDefault(); if (a.getAttribute('aria-disabled') === 'true') return; action(); closeMenu(); });
        li.append(a); list.append(li); navigation.push({li, a, target, title, sub, action}); return li;
      }
      function go(target) {
        requestAnimationFrame(() => {
          const el = typeof target === 'string' ? panel.querySelector('#' + CSS.escape(target)) : target;
          if (!el) return;
          el.scrollIntoView({block: 'start', behavior: 'auto'}); el.focus({preventScroll: true}); track();
        });
      }
      function phase(index) {
        if (panel.dataset.activeStage === 'reference') chrome.querySelector('[data-ar-action="full"]').click();
        if (window.RC_CONTINUOUS) { go(prefix + (index ? 'phase-' + index : 'mo-dau')); return; }
        const button = chrome.querySelector('[data-ar-action="phase"][data-phase="' + index + '"]'); if (button && !button.disabled) button.click();
        go(prefix + (index ? 'phase-' + index : 'mo-dau'));
      }
      addLink('Mở đầu', prefix + 'mo-dau', toc, () => phase(0));
      sourceTargets.forEach(({target, title, children}) => {
        const action = el => {if(el.matches('.gl-discovery'))el.open=true; if (!window.RC_CONTINUOUS && panel.dataset.activeStage !== 'reference') chrome.querySelector('[data-ar-action="full"]').click(); go(el); };
        const li = addLink(title, target.id, toc, () => action(target));
        if (children.length) { const sub = create('ul', 'sub'); li.append(sub); children.forEach(child => addLink(child.title, child.target.id, sub, () => action(child.target), true)); }
      });
      const phaseLinks = [];
      const acts = create('div', 'acts-box'); acts.innerHTML = '<b>0</b> / ' + activityCount + ' hoạt động đã đối chiếu<div class="pips">' + '<i></i>'.repeat(activityCount) + '</div>';
      rail.append(brand, code, ringBox, toc, acts);
      const scrim = create('div', 'scrim'), topbar = create('div', 'topbar');if(document.body.classList.contains('is-standalone'))topbar.append(logo.cloneNode(true));topbar.append(create('span','reading-current-lesson',COURSE.code+' · Bài '+numbers[1]+'.'+numbers[2]));
      const menu = create('button', 'mb'); menu.type = 'button'; menu.innerHTML = icon('menu');
      menu.setAttribute('aria-label', 'Mở mục lục'); menu.setAttribute('aria-expanded', 'false');
      rail.id = prefix + 'rail'; menu.setAttribute('aria-controls', rail.id);
      const milestones = create('nav', 'reading-milestones'); milestones.setAttribute('aria-label', 'Các mốc nội dung');
      const milestoneList = create('div', 'reading-milestones-list');
      navigation.filter(item => !item.sub).forEach(item => {
        const link = create('a', 'reading-milestone'); link.href = '#' + item.target;
        link.setAttribute('aria-label', item.title); link.title = item.title;
        const tooltip=create('span','milestone-label',item.title);link.append(tooltip);
        const positionLabel=()=>{if(innerWidth<=980){tooltip.style.left='12px';tooltip.style.top='auto';tooltip.style.bottom='16px';return;}tooltip.style.bottom='auto';const r=link.getBoundingClientRect();tooltip.style.left=Math.min(innerWidth-320,r.right+8)+'px';tooltip.style.top=Math.min(innerHeight-80,Math.max(12,r.top))+'px';};link.addEventListener('pointerenter',positionLabel);link.addEventListener('focus',positionLabel);
        const dot = create('span', 'milestone-dot'); dot.setAttribute('aria-hidden', 'true'); link.append(dot);
        link.addEventListener('click', event => { event.preventDefault(); item.action(); closeMenu(); });
        item.milestone = link; milestoneList.append(link);
      });
      milestones.append(milestoneList);
      const scrollStatus = create('span', 'reading-scroll-status', 'Đã đọc 0%');
      const mobileProgress = create('div', 'pg');
      mobileProgress.setAttribute('role', 'progressbar'); mobileProgress.setAttribute('aria-label', 'Tiến trình cuộn đọc');
      mobileProgress.setAttribute('aria-valuemin', '0'); mobileProgress.setAttribute('aria-valuemax', '100'); mobileProgress.setAttribute('aria-valuenow', '0');
      topbar.append(menu, scrollStatus, mobileProgress); content.prepend(topbar);
      panel.classList.add('shell', 'has-reading-toc'); panel.append(scrim, milestones, rail, content);
      const mobile = window.matchMedia('(max-width:980px)');
      let closeTimer, suppressFocusOpen = false;
      function syncSidebar() {
        const expanded = panel.classList.contains('reading-menu');
        menu.setAttribute('aria-expanded', String(expanded));
        menu.setAttribute('aria-label', expanded ? 'Đóng mục lục' : 'Mở mục lục');
        rail.inert = !expanded; rail.setAttribute('aria-hidden', String(!expanded));
        if (mobile.matches) {
          if (menu.parentElement !== topbar || topbar.firstElementChild !== menu) topbar.prepend(menu);
          if (milestones.parentElement !== content) topbar.after(milestones);
        } else {
          if (milestones.parentElement !== panel) panel.insertBefore(milestones, rail);
          if (menu.parentElement !== milestones) milestones.prepend(menu);
        }
        requestAnimationFrame(track);
      }
      const closeMenu = () => { clearTimeout(closeTimer); panel.classList.remove('reading-menu'); syncSidebar(); };
      const openMenu = () => { clearTimeout(closeTimer); panel.classList.add('reading-menu'); syncSidebar(); };
      function scheduleClose() {
        clearTimeout(closeTimer);
        closeTimer = setTimeout(() => { if (!rail.contains(document.activeElement)) closeMenu(); }, 180);
      }
      [menu, rail].forEach(element => {
        element.addEventListener('pointerenter', event => { if (!mobile.matches && event.pointerType !== 'touch') openMenu(); });
        element.addEventListener('pointerleave', event => { if (!mobile.matches && event.pointerType !== 'touch') scheduleClose(); });
        element.addEventListener('focusin', () => { if (!mobile.matches && !suppressFocusOpen) openMenu(); });
        element.addEventListener('focusout', event => { if (!rail.contains(event.relatedTarget) && !menu.contains(event.relatedTarget)) scheduleClose(); });
      });
      menu.addEventListener('click', () => {
        if (mobile.matches && panel.classList.contains('reading-menu')) closeMenu(); else openMenu();
      });
      menu.addEventListener('keydown', event => { if (event.key === 'ArrowDown') { event.preventDefault(); openMenu(); rail.querySelector('a')?.focus(); } });
      document.addEventListener('pointerdown', event => { if (panel.classList.contains('reading-menu') && !rail.contains(event.target) && !menu.contains(event.target)) closeMenu(); });
      scrim.addEventListener('click', closeMenu);
      mobile.addEventListener('change', closeMenu);
      const view = panel.closest('.course-view');
      const hiddenMenuObserver = new MutationObserver(() => {
        if (panel.classList.contains('reading-menu') && (panel.classList.contains('hidden') || !view.classList.contains('active-view'))) closeMenu();
      });
      hiddenMenuObserver.observe(panel, {attributes:true,attributeFilter:['class']});
      hiddenMenuObserver.observe(view, {attributes:true,attributeFilter:['class']});
      panel.addEventListener('keydown', event => {
        if (event.key !== 'Escape') return;
        if (panel.classList.contains('reading-menu')) { event.preventDefault(); closeMenu(); suppressFocusOpen = true; menu.focus(); requestAnimationFrame(() => { suppressFocusOpen = false; }); }
      });
      begin.addEventListener('click', event => { event.preventDefault(); phase(0); });

      function decorate() {
        panel.querySelectorAll('.dv-engine').forEach(engine => {
          engine.classList.add('act'); engine.querySelector('.dv-format')?.classList.add('act-label');
        });
        const stageClasses = ['ar-entry','gl-discovery-intro'];
        chrome.querySelectorAll('.gl-panel').forEach(section => {
        if (section && !section.classList.contains('sec')) {
          const stage = stageClasses.findIndex(name => section.classList.contains(name));
          section.classList.add('sec'); section.id = prefix + (stage > 0 ? 'phase-' + stage : 'mo-dau'); section.tabIndex = -1;
          const wrap = create('div', 'wrap'), head = create('div', 'sec-head');
          const kicker = section.querySelector(':scope > .gl-kicker'), h = section.querySelector(':scope > h4');
          if (kicker && h) {
            const num = create('span', 'sec-num', stage === 0 ? '00' : String(sections.length + stage - 1).padStart(2, '0')); num.setAttribute('aria-hidden', 'true');
            kicker.textContent = kicker.textContent.replace(/^\d+\s*·\s*/, '');
            kicker.classList.add('kicker'); head.append(num, kicker, h); wrap.append(head);
          }
          wrap.append(...section.childNodes); section.append(wrap);
        }
        section?.querySelectorAll('.dv-engine').forEach(engine => engine.classList.add('act'));
        const label = section?.querySelector('.dv-format'); if (label) label.classList.add('act-label');
        });
        panel.querySelectorAll('.reading-concept-check .dv-engine').forEach(engine=>engine.classList.add('act'));
        const state = window.RCActiveReading.getState(key);
        const count = Number(state.entryDone) + state.explored.filter((v,i)=>v&&data.discoveries[i]?.type!=='reading').length;
        acts.querySelector('b').textContent = count;
        [...acts.querySelectorAll('.pips i')].forEach((pip, i) => pip.classList.toggle('on', i < count));
        phaseLinks.forEach(({a, index}) => {
          const locked = !window.RC_CONTINUOUS && !!chrome.querySelector('[data-ar-action="phase"][data-phase="' + index + '"]')?.disabled;
          a.setAttribute('aria-disabled', String(locked)); if (locked) a.title = 'Hoàn thành phần học trước để mở mục này'; else a.removeAttribute('title');
        });
      }
      new MutationObserver(() => { decorate(); track(); }).observe(chrome, {childList: true});
      ['input', 'change', 'click'].forEach(name => panel.addEventListener(name, () => requestAnimationFrame(decorate)));
      let queued = false;
      function track() {
        if (queued || !panel.getClientRects().length) return; queued = true;
        requestAnimationFrame(() => {
          queued = false;
          const root = panel.closest('.reading-workspace-content'), bounds = panel.getBoundingClientRect(), vh = root?.clientHeight || window.innerHeight, rootTop = root?.getBoundingClientRect().top || 0;
          const progress = Math.min(1, Math.max(0, rootTop - bounds.top) / Math.max(1, bounds.height - vh));
          const percent = Math.round(progress * 100);
          rail.querySelector('.fg').setAttribute('stroke-dashoffset', String(138.2 * (1 - progress))); rail.querySelector('.reading-percent').textContent = percent + '%'; mobileProgress.style.width = progress * 100 + '%';
          scrollStatus.textContent = 'Đã đọc ' + percent + '%'; mobileProgress.setAttribute('aria-valuenow', String(percent));
          let current;
          navigation.forEach(item => {
            const target = panel.querySelector('#' + CSS.escape(item.target)); item.li.classList.remove('cur'); item.a.removeAttribute('aria-current');
            item.milestone?.classList.remove('is-current'); item.milestone?.removeAttribute('aria-current');
            if (!target?.getClientRects().length) return;
            const rc = target.getBoundingClientRect(),state=window.RCActiveReading.getState(key);
            let completed=false;
            if(item.target===prefix+'mo-dau')completed=state.entryDone;
            else if(target.matches('.gl-discovery'))completed=data.discoveries[Number(target.dataset.discovery)]?.type!=='reading'&&state.explored[Number(target.dataset.discovery)];
            else if(target.querySelector('.gl-discovery')){const checks=[...target.querySelectorAll('.gl-discovery')].filter(el=>data.discoveries[Number(el.dataset.discovery)]?.type!=='reading');completed=checks.length>0&&checks.every(el=>state.explored[Number(el.dataset.discovery)]);}
            item.li.classList.toggle('done',!!completed);
            item.milestone?.classList.toggle('is-read', rc.bottom < rootTop + vh * .62);
            if (rc.top <= rootTop + vh * .35) current = item;
          });
          if (current) {
            current.li.classList.add('cur'); current.a.setAttribute('aria-current', 'location');
            const main = current.sub ? navigation.find(item => item.li === current.li.parentElement.closest('li')) : current;
            if (main) { main.li.classList.add('cur'); main.milestone?.classList.add('is-current'); main.milestone?.setAttribute('aria-current', 'location'); }
          }
        });
      }
      const pageHeader = document.body.querySelector(':scope > header');
      const updateHeaderOffset = () => panel.style.setProperty('--reading-header-offset', (document.body.classList.contains('is-standalone') ? 0 : pageHeader?.getBoundingClientRect().height || 0) + 'px');
      if (pageHeader) new ResizeObserver(updateHeaderOffset).observe(pageHeader);
      updateHeaderOffset();
      document.addEventListener('scroll', track, {passive: true, capture: true}); window.addEventListener('resize', track); decorate(); syncSidebar(); track();
      if (document.body.classList.contains('is-standalone') && window.RC_INITIAL_HASH === '#mo-dau') go(prefix + 'mo-dau');
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
