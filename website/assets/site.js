(() => {
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const wait = (ms) => new Promise((r) => setTimeout(r, still.matches ? 0 : ms));

  /* nav: thin after the first screen; mobile menu */
  const nav = $('.nav');
  const onScroll = () => nav.classList.toggle('is-thin', scrollY > Math.min(innerHeight * 0.5, 240));
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  const menu = $('.menu');
  const setMenu = (open) => {
    nav.classList.toggle('is-open', open);
    menu.setAttribute('aria-expanded', String(open));
    menu.textContent = open ? 'Close' : 'Menu';
  };
  menu.addEventListener('click', () => setMenu(!nav.classList.contains('is-open')));
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && nav.classList.contains('is-open')) { setMenu(false); menu.focus(); } });
  $$('.nav-links a').forEach((a) => a.addEventListener('click', () => setMenu(false)));
  matchMedia('(min-width: 60.01rem)').addEventListener('change', () => setMenu(false));

  /* copy */
  $$('[data-copy]').forEach((button) => {
    const source = document.getElementById(button.dataset.copy);
    const status = $('#copy-status');
    let timer;
    button.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText([...source.children].map((l) => l.textContent).join('\n') + '\n');
        button.textContent = 'Copied';
        status.textContent = 'Command copied';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(source);
        getSelection().removeAllRanges();
        getSelection().addRange(range);
        button.textContent = 'Press Ctrl+C';
        status.textContent = 'Copy blocked. The command is selected.';
      }
      clearTimeout(timer);
      timer = setTimeout(() => { button.textContent = 'Copy'; status.textContent = ''; }, 1800);
    });
  });

  /* lock: states is [phase1, phase2, phase3] of '', busy, ok, bad */
  const LABEL = { '': 'PENDING', busy: 'IN_PROGRESS', ok: 'VERIFIED', bad: 'REFUSED' };
  const setLock = (lock, states, { closed = false, ticket = '' } = {}) => {
    states.forEach((state, i) => {
      const slab = $('.s' + (i + 1), lock);
      slab.classList.remove('is-busy', 'is-ok', 'is-bad');
      if (state) slab.classList.add('is-' + state);
      $('.status', slab).textContent = LABEL[state];
    });
    lock.classList.toggle('is-closed', closed);
    lock.classList.toggle('has-ticket', !!ticket);
    if (ticket) $('.ticket', lock).textContent = ticket;
  };

  /* pointer tilt */
  if (matchMedia('(hover: hover) and (pointer: fine)').matches && !still.matches) {
    const locks = $$('.lock');
    addEventListener('pointermove', (e) => {
      locks.forEach((lock) => {
        lock.style.setProperty('--rx', ((e.clientX / innerWidth - 0.5) * 18).toFixed(1) + 'deg');
        lock.style.setProperty('--ry', ((0.5 - e.clientY / innerHeight) * 10).toFixed(1) + 'deg');
      });
    }, { passive: true });
  }

  /* autoplay: phases light in turn, evidence lands, shackle closes */
  $$('.lock[data-play]').forEach((lock) => {
    let run = 0;
    const play = async () => {
      const id = ++run;
      const s = ['', '', ''];
      setLock(lock, s);
      for (let i = 0; i < 3; i++) {
        await wait(350); if (id !== run) return;
        s[i] = 'busy'; setLock(lock, s);
        await wait(550); if (id !== run) return;
        setLock(lock, s, { ticket: `phase 0${i + 1} evidence` });
        await wait(550); if (id !== run) return;
        s[i] = 'ok'; setLock(lock, s);
      }
      await wait(300); if (id !== run) return;
      setLock(lock, s, { closed: true });
    };
    play();
    const again = $('[data-replay]');
    if (again) again.addEventListener('click', play);
  });

  /* scroll story */
  const story = $('.story .lock');
  if (story) {
    const STATES = {
      plan: [['', '', '']],
      build: [['busy', '', '']],
      verify: [['ok', 'busy', ''], { ticket: 'tests and evidence' }],
      gate: [['ok', 'ok', 'ok'], { closed: true }],
    };
    const show = (name) => setLock(story, ...STATES[name]);
    show('plan');
    const io = new IntersectionObserver((entries) => entries.forEach((e) => { if (e.isIntersecting) show(e.target.dataset.state); }), { rootMargin: '-55% 0px -35% 0px' });
    $$('.step').forEach((s) => io.observe(s));
  }

  /* terminal output */
  const data = window.PHASELOCK_RUNS;
  const lineClass = (l) => l.startsWith('- ') ? 'warn' : /FAILED/.test(l) ? 'fail' : /PASSED/.test(l) ? 'pass' : l.startsWith('$') || l.startsWith('Note') ? 'dim' : '';
  const paint = (term, key) => {
    $('pre', term).replaceChildren(...('$ python scripts/validate_plan.py demo --strict\n' + data[key].out).split('\n').map((l) => {
      const span = document.createElement('span');
      span.className = lineClass(l);
      span.textContent = l;
      return span;
    }));
  };
  const typeOut = async (term) => {
    const run = (term.run = (term.run || 0) + 1);
    const lines = $$('pre span', term);
    lines.forEach((l) => l.classList.remove('on'));
    term.classList.add('typing');
    for (const line of lines) {
      line.classList.add('on');
      await wait(line.textContent.startsWith('$') ? 450 : 120);
      if (term.run !== run) return;
    }
    term.classList.remove('typing');
  };
  $$('.term[data-runs]').forEach((term) => {
    const buttons = $$('button[data-run]', term);
    const show = (b) => {
      buttons.forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      paint(term, b.dataset.run);
    };
    buttons.forEach((b) => b.addEventListener('click', () => { show(b); typeOut(term); }));
    show(buttons[0]);
    new IntersectionObserver(([e], io) => { if (e.isIntersecting) { io.disconnect(); typeOut(term); } }, { threshold: 0.3 }).observe(term);
  });

  /* simulator */
  const sim = $('.sim');
  if (sim) {
    const lock = $('.lock', sim);
    const form = $('form', sim);
    const term = $('.term', sim);
    const verdict = $('.verdict', sim);
    const read = () => { const f = new FormData(form); return [f.get('status'), f.get('tests'), f.get('evidence')]; };
    const idle = () => {
      setLock(lock, ['ok', 'busy', '']);
      lock.classList.remove('is-refused');
      verdict.textContent = 'Edit the Phase 02 row, then run the validator.';
      verdict.dataset.tone = 'idle';
    };
    form.addEventListener('change', idle);
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const [status, tests, evidence] = read();
      const key = `${status}|${tests}|${evidence}`;
      paint(term, key);
      typeOut(term);
      lock.classList.remove('is-refused');
      void lock.offsetWidth;
      verdict.dataset.tone = data[key].code ? 'refused' : status !== 'VERIFIED' ? 'idle' : evidence === 'file' ? 'passed' : 'cheated';
      if (data[key].code) {
        setLock(lock, ['ok', 'bad', '']);
        lock.classList.add('is-refused');
        verdict.textContent = 'Refused. The lock stays open. Read the warnings, fix the row and run it again.';
      } else if (status !== 'VERIFIED') {
        setLock(lock, ['ok', 'busy', '']);
        verdict.textContent = 'Passed, because nothing is claimed yet. Phase 02 is still in progress.';
      } else {
        setLock(lock, ['ok', 'ok', ''], { closed: true, ticket: evidence === 'prose' ? 'looks good to me' : 'pytest.log' });
        verdict.textContent = evidence === 'file' ? 'Passed. The row has a test result and names a log file that exists.'
          : evidence === 'prose' ? 'You cheated and it passed. The validator reads text and cannot tell that this sentence is not proof. The audit step and human review have to.'
          : 'You cheated and it passed. The file exists but is empty. The validator checks that it exists, not what is inside.';
      }
    });
    idle();
  }

  /* adapters marquee */
  const marquee = $('.marquee');
  const pause = $('[data-pause]');
  if (marquee && pause) pause.addEventListener('click', () => {
    const on = marquee.classList.toggle('paused');
    pause.textContent = on ? 'Play' : 'Pause';
    pause.setAttribute('aria-label', on ? 'Play the adapter names' : 'Pause the adapter names');
  });

  /* section reveals */
  const seen = new IntersectionObserver((entries) => entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); } }), { rootMargin: '0px 0px -6% 0px' });
  $$('.reveal').forEach((el) => seen.observe(el));
})();
