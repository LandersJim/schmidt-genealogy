/* "Know something about this?" : one small form that knows which page it was opened from.
   Fb.link(kind, title, hash, label, img) returns the button; everything else is handled here.
   Two ways to answer: type a comment (emailed by Web3Forms), or send a photo or document from the visitor's own mail app.
   KEY is the Web3Forms access key: it is meant to be public and can only send mail to ADDRESS's account. */
window.Fb = (() => {
  const ADDRESS = 'schmidtfamilyarchive46@gmail.com';
  const KEY = '58828bbe-7838-4aef-831a-cb9188c1b6bf', SEND = 'https://api.web3forms.com/submit';
  const SITE = 'https://landersjim.github.io/schmidt-genealogy/';
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
  const store = {get(k) { try { return JSON.parse(sessionStorage.getItem(k)); } catch { return null; } }, set(k, v) { try { sessionStorage.setItem(k, JSON.stringify(v)); } catch { /* storage blocked */ } }};
  const link = (kind, title, hash, label, img = '') => `<button type="button" class="fb-open" data-kind="${esc(kind)}" data-title="${esc(title)}" data-hash="${esc(hash)}" data-img="${esc(img)}">${esc(label)}</button>`;

  const dlg = document.createElement('dialog');
  dlg.className = 'fb'; dlg.setAttribute('aria-labelledby', 'fb-h');
  document.body.append(dlg);
  let page = null, mode = 'comment', sending = false;
  const subject = () => `${page.title} (${page.kind})`;
  const url = () => SITE + '#' + page.hash;
  const mailto = () => `mailto:${ADDRESS}?subject=${encodeURIComponent(subject())}&body=${encodeURIComponent(`\r\n\r\nAbout this page: ${url()}`)}`;
  const draftKey = () => 'fb-draft-' + page.hash;

  function shell(body) {
    dlg.innerHTML = `<div class="fb-top"><h2 id="fb-h" tabindex="-1">Know something about this?</h2><button type="button" class="fb-x" aria-label="Close">\u00d7</button></div>
      <div class="fb-page">${page.img ? `<img src="${esc(page.img)}" alt="">` : ''}<div><span>${esc(page.kind)}</span><b>${esc(page.title)}</b></div></div>${body}`;
    dlg.querySelector('.fb-x').onclick = () => dlg.close();
  }
  const tabs = () => `<div class="fb-tabs" role="group" aria-label="How would you like to answer?">
      <button type="button" data-mode="comment" aria-pressed="${mode === 'comment'}">Write a comment</button>
      <button type="button" data-mode="photo" aria-pressed="${mode === 'photo'}">Send a photo or document</button></div>`;
  function draw() {
    const d = store.get(draftKey()) || {}, me = store.get('fb-me') || {};
    shell(tabs() + (mode === 'comment' ? `<form id="fb-form" novalidate>
        <label for="fb-text">What do you know?</label>
        <textarea id="fb-text" rows="5" placeholder="A correction, a memory, a name\u2026">${esc(d.text)}</textarea>
        <div class="fb-two"><div><label for="fb-name">Your name</label><input id="fb-name" autocomplete="name" value="${esc(me.name)}"></div>
        <div><label for="fb-email">Your email <small>optional</small></label><input id="fb-email" type="email" autocomplete="email" value="${esc(me.email)}"></div></div>
        <p class="fb-hint">Add your email if you\u2019d like a reply. It won\u2019t appear on the site. Your comment is emailed to Jim through a form service called Web3Forms.</p>
        <input class="fb-trap" type="checkbox" id="fb-trap" tabindex="-1" autocomplete="off" aria-hidden="true">
        <p class="fb-err" id="fb-err" role="alert"></p>
        <button class="btn solid" type="submit">Send</button></form>`
      : `<p>This opens an email in your own mail app, with the address and the name of this page filled in. Attach your photo or file there and send it.</p>
        <a class="btn solid" id="fb-mail" href="${esc(mailto())}">Open my email</a>
        <div class="fb-manual"><h3>If nothing opens</h3><p>Send it from any email account, using these:</p>
          ${[['Address', ADDRESS], ['Subject', subject()]].map(([k, v]) => `<div class="fb-copy"><span>${k}</span><b>${esc(v)}</b><button type="button" data-copy="${esc(v)}">Copy</button></div>`).join('')}</div>`));
    dlg.querySelectorAll('[data-mode]').forEach(b => b.onclick = () => { mode = b.dataset.mode; draw(); dlg.querySelector(`[data-mode=${mode}]`).focus(); });
    dlg.querySelectorAll('[data-copy]').forEach(b => b.onclick = async () => {
      try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = 'Copied'; }
      catch { const r = document.createRange(); r.selectNodeContents(b.previousElementSibling); getSelection().removeAllRanges(); getSelection().addRange(r); b.textContent = 'Selected'; }
      setTimeout(() => { b.textContent = 'Copy'; }, 1800);
    });
    const form = dlg.querySelector('#fb-form');
    if (form) {
      const [t, n, e] = ['fb-text', 'fb-name', 'fb-email'].map(i => form.querySelector('#' + i));
      t.oninput = () => store.set(draftKey(), {text: t.value});
      n.oninput = e.oninput = () => store.set('fb-me', {name: n.value, email: e.value});
      form.onsubmit = ev => {
        ev.preventDefault();
        const bad = !t.value.trim() ? [t, 'Please write what you know first.'] : !n.value.trim() ? [n, 'Please add your name, so the family knows who it came from.'] : e.value.trim() && !/^\S+@\S+\.\S+$/.test(e.value.trim()) ? [e, 'That email address doesn\u2019t look complete.'] : null;
        [t, n, e].forEach(x => x.removeAttribute('aria-invalid'));
        if (bad) { form.querySelector('#fb-err').textContent = bad[1]; bad[0].setAttribute('aria-invalid', 'true'); bad[0].focus(); return; }
        send(form, {subject: 'Comment: ' + subject(), from_name: 'Schmidt family site', name: n.value.trim(), ...(e.value.trim() && {email: e.value.trim()}),
          comment: t.value.trim(), page: page.title, link: url(), botcheck: form.querySelector('#fb-trap').checked ? 'yes' : ''});
      };
    }
  }
  async function send(form, msg) {
    if (sending) return;
    const btn = form.querySelector('[type=submit]'), err = form.querySelector('#fb-err'), key = draftKey();
    sending = true; btn.disabled = true; btn.textContent = 'Sending\u2026'; err.textContent = '';
    const stop = new AbortController(), timer = setTimeout(() => stop.abort(), 20000);
    let ok = false;
    try {
      const res = await fetch(SEND, {method: 'POST', signal: stop.signal, headers: {'Content-Type': 'application/json', Accept: 'application/json'}, body: JSON.stringify({access_key: KEY, ...msg})});
      ok = res.ok && (await res.json()).success === true;
    } catch { /* offline, blocked or timed out: say so below */ }
    clearTimeout(timer); sending = false;
    if (ok) store.set(key, {});
    if (!form.isConnected) return; // closed or moved on while it was sending; a failed one is still saved as a draft
    if (ok) return thanks();
    btn.disabled = false; btn.textContent = 'Send';
    err.textContent = `That didn\u2019t send. Your words are still here, so you can try again, or email them to ${ADDRESS}.`;
  }
  function thanks() {
    shell(`<div class="fb-thanks"><h3>Thank you</h3><p>Your message is on its way, along with the page it\u2019s about. Jim reads every one before anything on the site changes.</p><button type="button" class="btn" id="fb-done">Back to the page</button></div>`);
    dlg.querySelector('#fb-done').onclick = () => dlg.close();
    dlg.querySelector('#fb-h').focus();
  }
  document.addEventListener('click', e => {
    const b = e.target.closest('.fb-open');
    if (!b) return;
    page = {kind: b.dataset.kind, title: b.dataset.title, hash: b.dataset.hash, img: b.dataset.img};
    if (!page.hash) { // the footer link: whatever page is showing
      page.hash = location.hash.slice(1) || 'home';
      page.title = document.title.split(' \u00b7 ')[0]; page.kind = /^(person|fan|tree|clips)/.test(page.hash) ? 'Person' : 'Page';
    }
    mode = 'comment'; draw(); dlg.showModal(); dlg.querySelector('#fb-h').focus();
  });
  dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('keydown', e => { if (e.key === 'Escape') e.stopPropagation(); }); // keep the photo underneath open
  addEventListener('hashchange', () => dlg.open && dlg.close());
  return {link};
})();
