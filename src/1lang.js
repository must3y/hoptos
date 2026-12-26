/* ── Diller: anahtar Türkçe metnin kendisi ── */
const LANGS = [['tr', 'Türkçe'], ['en', 'English'], ['de', 'Deutsch'], ['es', 'Español'], ['pt', 'Português']], MISS = new Set(), DOMT = [];
let LG = save.lang || (() => { const c = (navigator.language || 'en').slice(0, 2).toLowerCase(); return LANGS.some(l => l[0] === c) ? c : 'en' })(), DICT = {};
const UP = s => s.toLocaleUpperCase(LG);
function L(s, ...a) { if (!s) return ''; let t = LG === 'tr' ? s : DICT[s]; if (t === undefined) { if (/[a-zçğıöşü]{2}/i.test(s)) MISS.add(s); t = s } for (let i = 0; i < a.length; i++) t = t.replace('{' + i + '}', a[i]); return t }
function setLang(l) { LG = l; const i = LANGS.findIndex(q => q[0] === l) - 1; DICT = {}; if (i >= 0) for (const r of TXT) DICT[r[0]] = r[i + 1]; document.documentElement.lang = l; if (!DOMT.length) { const w = document.createTreeWalker($('app'), 4); while (w.nextNode()) { const n = w.currentNode, t = n.nodeValue.trim(); if (/[a-zçğıöşü]{2}/i.test(t) && !n.parentElement.closest('style,h1,#load')) DOMT.push([n, t]) } } for (const [n, t] of DOMT) if (n.isConnected) n.nodeValue = L(t); $('hp').textContent = '‹'; for (const k in old) delete old[k] }
const TXT = [];
