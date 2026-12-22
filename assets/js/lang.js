(() => {
  const LANGS = [
    { code: 'en', label: 'English', short: 'EN', flag: 'gb' },
    { code: 'fr', label: 'Français', short: 'FR', flag: 'fr' },
    { code: 'es', label: 'Español', short: 'ES', flag: 'es' },
    { code: 'de', label: 'Deutsch', short: 'DE', flag: 'de' },
    { code: 'it', label: 'Italiano', short: 'IT', flag: 'it' },
    { code: 'nl', label: 'Nederlands', short: 'NL', flag: 'nl' },
    { code: 'ja', label: '日本語', short: 'JA', flag: 'jp' },
    { code: 'zh-CN', label: '中文', short: 'ZH', flag: 'cn' },
  ];

  const style = document.createElement('style');
  style.textContent = `
    .goog-te-banner-frame, .skiptranslate > iframe, #goog-gt-tt, .goog-te-balloon-frame, .VIpgJd-ZVi9od-ORHb-OEVmcd, .VIpgJd-ZVi9od-aZ2wEe-wOHMyf { display: none !important; }
    body { top: 0 !important; position: static !important; }
    .goog-text-highlight { background: none !important; box-shadow: none !important; }
    #google_translate_element { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); }
    font[style] { vertical-align: inherit !important; }
  `;
  document.head.appendChild(style);

  const readCookie = () => {
    const m = document.cookie.match(/(?:^|;\s*)googtrans=([^;]+)/);
    if (!m) return 'en';
    const parts = decodeURIComponent(m[1]).split('/');
    return parts[2] || 'en';
  };

  const writeCookie = code => {
    const host = location.hostname;
    const domains = ['', host, host.includes('.') ? '.' + host.split('.').slice(-2).join('.') : ''];
    domains.forEach(d => {
      const dom = d ? `;domain=${d}` : '';
      if (code === 'en') {
        document.cookie = `googtrans=;expires=Thu, 01 Jan 1970 00:00:00 GMT;path=/${dom}`;
      } else {
        document.cookie = `googtrans=/en/${code};path=/${dom}`;
      }
    });
  };

  const pageLangMeta = document.querySelector('meta[name="page-lang"]');
  const pageLang = pageLangMeta ? pageLangMeta.content : null;
  const altNode = document.getElementById('lang-alternates');
  const alternates = altNode ? JSON.parse(altNode.textContent) : {};
  let pref = null;
  try { pref = localStorage.getItem('site-lang'); } catch (e) {}

  let machine = null;
  if (pageLang) {
    if (pref && pref !== pageLang) {
      if (alternates[pref]) { location.replace(alternates[pref]); return; }
      if (pageLang !== 'en' && alternates.en) { writeCookie(pref); location.replace(alternates.en); return; }
      if (pageLang === 'en') { machine = pref; writeCookie(pref); }
    }
    if (!pref) writeCookie(pageLang);
  }

  const current = LANGS.find(l => l.code === (machine || pageLang || readCookie())) || LANGS[0];
  if (!pageLang) document.documentElement.lang = current.code === 'zh-CN' ? 'zh' : current.code;

  const build = mount => {
    mount.classList.add('notranslate', 'relative');
    mount.setAttribute('translate', 'no');
    mount.innerHTML = `
      <button type="button" class="lang-btn inline-flex h-11 items-center gap-2 rounded-full border border-white/20 bg-white/10 px-3.5 text-sm font-semibold text-white backdrop-blur transition hover:border-gold hover:bg-white/15" aria-haspopup="listbox" aria-expanded="false" aria-label="Choose language">
        <img src="https://flagcdn.com/w40/${current.flag}.png" alt="" width="20" height="15" class="h-[15px] w-5 rounded-sm object-cover shadow-sm">
        <span>${current.short}</span>
        <svg class="h-3.5 w-3.5 opacity-70" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2.5" aria-hidden="true"><path stroke-linecap="round" stroke-linejoin="round" d="m6 9 6 6 6-6"/></svg>
      </button>
      <ul class="lang-menu absolute right-0 top-full z-[60] mt-2 hidden w-52 overflow-hidden rounded-2xl bg-white py-2 text-sm text-ink shadow-2xl ring-1 ring-ink/10" role="listbox" aria-label="Languages">
        ${LANGS.map(l => `
          <li role="option" aria-selected="${l.code === current.code}">
            <button type="button" data-lang="${l.code}" class="flex w-full items-center gap-3 px-4 py-2.5 text-left transition hover:bg-gold/10 ${l.code === current.code ? 'font-bold text-gold' : 'font-medium'}">
              <img src="https://flagcdn.com/w40/${l.flag}.png" alt="" width="22" height="16" class="h-4 w-[22px] rounded-sm object-cover shadow-sm" loading="lazy">
              <span class="flex-1">${l.label}</span>
              ${l.code === current.code ? '<span aria-hidden="true">✓</span>' : ''}
            </button>
          </li>`).join('')}
      </ul>`;
    const btn = mount.querySelector('.lang-btn');
    const menu = mount.querySelector('.lang-menu');
    const close = () => { menu.classList.add('hidden'); btn.setAttribute('aria-expanded', 'false'); };
    btn.addEventListener('click', e => {
      e.stopPropagation();
      const open = menu.classList.toggle('hidden') === false;
      btn.setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('click', close);
    document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
    menu.querySelectorAll('[data-lang]').forEach(b => b.addEventListener('click', () => {
      const code = b.dataset.lang;
      if (code === current.code) { close(); return; }
      writeCookie(code);
      try { localStorage.setItem('site-lang', code); } catch (e) {}
      if (alternates[code]) location.href = alternates[code];
      else if (pageLang && pageLang !== 'en' && alternates.en) location.href = alternates.en;
      else location.reload();
    }));
  };

  const init = () => {
    document.querySelectorAll('[data-lang-switcher]').forEach(build);
    document.querySelectorAll('header a[href^="index"] span, footer strong').forEach(el => el.classList.add('notranslate'));
    if (current.code === 'en' || (pageLang && !machine)) return;
    const holder = document.createElement('div');
    holder.id = 'google_translate_element';
    document.body.appendChild(holder);
    window.googleTranslateElementInit = () => {
      new google.translate.TranslateElement({
        pageLanguage: 'en',
        includedLanguages: LANGS.map(l => l.code).join(','),
        autoDisplay: false,
      }, 'google_translate_element');
    };
    const s = document.createElement('script');
    s.src = 'https://translate.google.com/translate_a/element.js?cb=googleTranslateElementInit';
    s.async = true;
    document.body.appendChild(s);
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
