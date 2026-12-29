// The PhoneBox settings page uses absolute addresses ("/api/..."). Inside Home Assistant it lives under the ingress
// path, so every address the page asks for is moved there, and its own requests are marked with X-PhoneBox-Page.
(() => {
  const base = document.currentScript.dataset.base;
  if (!base) return;
  const move = (u) => {
    if (typeof u !== 'string' && !(u instanceof URL)) return u;
    let s = String(u);
    if (s.startsWith(location.origin + '/')) s = s.slice(location.origin.length);
    return s.startsWith('/') && !s.startsWith('//') && s !== base && !s.startsWith(base + '/') ? base + s : (u instanceof URL ? u.href : u);
  };
  const own = (u) => new URL(u, document.baseURI).href.startsWith(location.origin + base + '/');
  const fetch0 = window.fetch;
  window.fetch = (r, o) => {
    const q = r instanceof Request ? new Request(move(r.url), r) : move(r);
    if (!own(q instanceof Request ? q.url : q)) return fetch0(q, o);
    const h = new Headers(o?.headers ?? (q instanceof Request ? q.headers : undefined));
    h.set('X-PhoneBox-Page', '1');
    return fetch0(q, { ...o, headers: h });
  };
  const open0 = XMLHttpRequest.prototype.open, send0 = XMLHttpRequest.prototype.send;
  XMLHttpRequest.prototype.open = function (m, u, ...x) { const v = move(u); this.pbOwn = own(v); return open0.call(this, m, v, ...x); };
  XMLHttpRequest.prototype.send = function (b) { if (this.pbOwn) this.setRequestHeader('X-PhoneBox-Page', '1'); return send0.call(this, b); };
  const ES = window.EventSource;
  window.EventSource = class extends ES { constructor(u, o) { super(move(u), o); } };
  const attr0 = Element.prototype.setAttribute;
  Element.prototype.setAttribute = function (n, v) {
    return attr0.call(this, n, /^(src|href|poster|action)$/i.test(n) ? move(v) : v);
  };
  for (const [C, p] of [[HTMLImageElement, 'src'], [HTMLScriptElement, 'src'], [HTMLIFrameElement, 'src'], [HTMLMediaElement, 'src'],
    [HTMLSourceElement, 'src'], [HTMLAnchorElement, 'href'], [HTMLLinkElement, 'href']]) {
    const d = Object.getOwnPropertyDescriptor(C.prototype, p);
    Object.defineProperty(C.prototype, p, { ...d, set(v) { d.set.call(this, move(v)); } });
  }
  const winOpen0 = window.open;
  window.open = (u, ...x) => winOpen0.call(window, u === undefined ? u : move(u), ...x);
})();
