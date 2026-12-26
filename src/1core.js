// Üç boyut kütüphanesi: önce yandaki dosya, olmazsa CDN
const T = await import('./three.module.min.js');
const $ = i => document.getElementById(i), V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
const { sin, cos, PI, min, max, abs, floor, round, random, sqrt, hypot, atan2 } = Math, TAU = PI * 2;
const clamp = (v, a, b) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t, rnd = (a, b) => a + random() * (b - a), pick = a => a[floor(random() * a.length)];
const smooth = (a, b, x) => { x = clamp((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x) };
const seeded = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296 };
const angd = (a, b) => { let d = (b - a) % TAU; if (d > PI) d -= TAU; if (d < -PI) d += TAU; return d };

/* ── Kayıt ── */
const KEY = 'hoptos1';
/* Mağaza uygulamasında kayıt telefonun kalıcı deposuna da yazılır; tarayıcı deposu silinirse oradan döner */
const APP = window.Capacitor?.isNativePlatform?.() ? window.Capacitor : null;
if (APP) try { if (!localStorage.getItem(KEY)) { const r = await Promise.race([APP.nativePromise('Preferences', 'get', { key: KEY }), new Promise(f => setTimeout(f, 1500))]); if (r?.value) localStorage.setItem(KEY, r.value) } } catch { }
let keepT = 0; const keepSave = () => { clearTimeout(keepT); keepT = 0; APP.nativePromise('Preferences', 'set', { key: KEY, value: JSON.stringify(save) }).catch(() => { }) };
const save = Object.assign({ akce: 0, up: {}, done: {}, stat: {}, hero: 'tos', map: 0, dif: 0, wins: {}, best: 0, mv: .7, sv: .8, vib: true, cs: 1, chal: '', mode: 'yol', cw: {}, dd: '', db: {}, off: {}, seen: {}, fk: {}, skin: {}, own: {}, lang: '', q: -1, tut: 0 }, (() => { try { return JSON.parse(localStorage.getItem(KEY)) || {} } catch { return {} } })());
if (save.mute !== undefined) { if (save.mute) save.mv = save.sv = 0; delete save.mute }
const store = () => { try { localStorage.setItem(KEY, JSON.stringify(save)) } catch { } if (APP && !keepT) keepT = setTimeout(keepSave, 800) };
if (APP) document.addEventListener('visibilitychange', () => { if (document.hidden && keepT) keepSave() });

/* ── Çizim motoru ── */
const app = $('app'), ov = $('ov'), ox = ov.getContext('2d');
/* önce iyi ayarla, olmazsa en sade ayarla dene */
const ren = (() => { try { return new T.WebGLRenderer({ canvas: $('gl'), antialias: (devicePixelRatio || 1) < 2.5 && !(save.aq && save.aq.q < 1), powerPreference: 'high-performance' }) } catch { const c = $('gl').cloneNode(); $('gl').replaceWith(c); return new T.WebGLRenderer({ canvas: c, antialias: false }) } })();
ren.shadowMap.enabled = true; ren.shadowMap.type = T.PCFShadowMap;
const scene = new T.Scene(), cam = new T.PerspectiveCamera(60, 1, .2, 900);
scene.fog = new T.Fog(0xffffff, 45, 210);
const hemi = new T.HemisphereLight(0xffffff, 0x888888, 1.6), sun = new T.DirectionalLight(0xffffff, 2.4);
sun.castShadow = true; sun.shadow.mapSize.set(1536, 1536); { const c = sun.shadow.camera; c.left = c.bottom = -27; c.right = c.top = 27; c.near = 5; c.far = 130; sun.shadow.bias = -.0012; sun.shadow.normalBias = .05 }
scene.add(hemi, sun, sun.target);
const ramp = new T.DataTexture(new Uint8Array([105, 105, 105, 255, 175, 175, 175, 255, 240, 240, 240, 255, 255, 255, 255, 255]), 4, 1); ramp.minFilter = ramp.magFilter = T.NearestFilter; ramp.needsUpdate = true;

/* Döşenen gürültü dokusu: bulut, zemin ve lav hep bundan okur */
const noiseTex = (() => { const n = 256, d = new Uint8Array(n * n * 4), r = seeded(9), L = []; for (const f of [8, 16, 32, 64]) L.push([f, Float32Array.from({ length: f * f }, r)]); const s = (l, x, y) => { const [f, a] = l, u = x * f / n, v = y * f / n, i = floor(u), j = floor(v), q = u - i, w = v - j, e = q * q * (3 - 2 * q), g = w * w * (3 - 2 * w), A = (i, j) => a[(j % f) * f + i % f]; return lerp(lerp(A(i, j), A(i + 1, j), e), lerp(A(i, j + 1), A(i + 1, j + 1), e), g) }; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) { const i = (y * n + x) * 4, a = s(L[0], x, y), b = s(L[1], x, y), c = s(L[2], x, y), e = s(L[3], x, y); d[i] = (a * .5 + b * .27 + c * .15 + e * .08) * 255; d[i + 1] = (b * .5 + c * .3 + e * .2) * 255; d[i + 2] = e * 255; d[i + 3] = 255 } const t = new T.DataTexture(d, n, n); t.wrapS = t.wrapT = T.RepeatWrapping; t.minFilter = T.LinearMipmapLinearFilter; t.magFilter = T.LinearFilter; t.generateMipmaps = true; t.needsUpdate = true; return t })();

/* ── Haritalar ── */
const SZ = 230, N = 220, CS = SZ / N, HM = new Float32Array((N + 1) ** 2), AX = new Float32Array((N + 1) ** 2 * 3);
let nseed = 1; const nh = (i, j) => { let h = Math.imul(i, 374761393) + Math.imul(j, 668265263) + Math.imul(nseed, 1274126177) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296 };
const vn = (x, z) => { const i = floor(x), j = floor(z), u = x - i, v = z - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v); return lerp(lerp(nh(i, j), nh(i + 1, j), a), lerp(nh(i, j + 1), nh(i + 1, j + 1), a), b) };
const fbm = (x, z) => vn(x, z) * .55 + vn(x * 2.03 + 7, z * 2.03 + 3) * .28 + vn(x * 4.1 + 1, z * 4.1 + 9) * .17;
const MAPS = [
  { id: 'peri', name: 'Balon Vadisi', sub: 'Gün doğarken bacalar ve balonlar', hor: 0xffd9ae, zen: 0x4f9fe0, sun: 0xfff0d2, hemi: 0xcfe2ff, gnd: 0xd99a78, cl: 0xffffff, sd: [.55, .62, .42], a: 0xf0c08c, b: 0xe2a26e, g1: 0x8fb646, g2: 0xc3cc58, s: [0xf6d9b4, 0xe88f6c, 0xc9695a], tint: [1, 1, 1], glow: 0, bpm: 236, met: [2, 2, 3], seed: 5,
    gen(x, z) { const a = clamp(fbm(x / 44, z / 44) * 1.5 - .25, 0, 1), t = a * 6.2, f = floor(t), fr = t - f, w = lerp(.12, .46, smooth(.42, .6, vn(x / 26 + 50, z / 26))), h = (f + smooth(.5 - w, .5 + w, fr)) * 2.25 + fbm(x / 11 + 90, z / 11) * .9; return [h, 0, smooth(.4, .55, fbm(x / 17 + 20, z / 17 + 60))] } },
  { id: 'ak', name: 'Turkuaz Teraslar', sub: 'Turkuaz havuzlar, eski sütunlar', hor: 0xffe0e6, zen: 0x2f8fd8, sun: 0xfff6e2, hemi: 0xd8f0ff, gnd: 0xa8c8c8, cl: 0xffffff, sd: [-.5, .7, .35], a: 0xf4efe2, b: 0xe2d8c4, g1: 0x3f9a6a, g2: 0x7fc276, s: [0xffffff, 0xe9d9bd, 0xcfb48c], tint: [1.5, .62, .28], glow: 0, bpm: 252, met: [2, 3, 2, 2], seed: 23,
    gen(x, z) { const q = .5 * abs(sin(x * .21 + 3 * vn(x / 14, z / 14)) * sin(z * .19 + 2)), a = clamp(fbm(x / 58, z / 58) * 1.55 - .28, 0, 1), t = a * 8 + q, f = floor(t), fr = t - f, w = lerp(.06, .4, smooth(.5, .66, vn(x / 22 + 9, z / 22))), p = fr < .5 ? fr + .5 : fr - .5, lip = smooth(w, w + .05, p) * (1 - smooth(w + .07, w + .16, p)) * (w < .16 ? 1 : 0), h = (f + smooth(.5 - w, .5 + w, fr)) * 1.75 + lip * .22; const pool = w < .2 ? smooth(w + .12, w + .19, p) * (1 - smooth(.8, .9, p)) * smooth(.36, .46, vn(x / 19 + 4, z / 19 + 8)) : 0; return [h - pool * .22, pool, pool > .05 ? 0 : smooth(.56, .68, fbm(x / 20 + 3, z / 20 + 40))] } },
  { id: 'kor', name: 'Kor Dağı', sub: 'Gece, bazalt ve akan lav', hor: 0xc2527a, zen: 0x1c1f5e, sun: 0xffd0b8, hemi: 0x9a8cff, gnd: 0x7a2f3a, cl: 0x7a4a9a, sd: [.35, .6, -.55], a: 0x7a629a, b: 0x624e84, g1: 0xb04a6a, g2: 0xf08a5a, s: [0x9a86c0, 0x5f4c88, 0x413262], tint: [.35, 1.35, 1.05], glow: 1, bpm: 268, met: [2, 2, 2, 3], seed: 41,
    gen(x, z) { const a = clamp(fbm(x / 40, z / 40) * 1.5 - .25, 0, 1), rv = abs(fbm(x / 52 + 31, z / 52 + 12) - .5), lava = 1 - smooth(.013, .027, rv), t = a * 5.4, f = floor(t), fr = t - f, w = lerp(.11, .44, smooth(.46, .62, vn(x / 24 + 70, z / 24))); let h = (f + smooth(.5 - w, .5 + w, fr)) * 2.6 + fbm(x / 9 + 3, z / 9) * .7; h = lerp(h, 1.1, 1 - smooth(.03, .11, rv)); return [h - lava * .45, lava, lava > .02 ? 0 : smooth(.5, .62, fbm(x / 15 + 8, z / 15 + 77))] } },
  { id: 'kar', name: 'Buz Yaylası', sub: 'Donmuş göller, ahşap evler', hor: 0xffd3dc, zen: 0x3a6fd0, sun: 0xfff0e0, hemi: 0xc8dcff, gnd: 0x8fa8d8, cl: 0xffffff, sd: [.6, .42, .5], a: 0xf4f8ff, b: 0xd6e4fa, g1: 0x8fb0b8, g2: 0xd8ecf0, s: [0xffffff, 0x9db4dc, 0x6c84b8], tint: [1.5, .35, .55], glow: 0, bpm: 244, met: [3, 2, 2], seed: 63,
    gen(x, z) { const a = clamp(fbm(x / 50, z / 50) * 1.5 - .25, 0, 1), t = a * 5.6, f = floor(t), fr = t - f, w = lerp(.13, .47, smooth(.4, .58, vn(x / 28 + 33, z / 28))), h = (f + smooth(.5 - w, .5 + w, fr)) * 2.2 + fbm(x / 13 + 4, z / 13) * 1.1, ice = (1 - smooth(.24, .32, a)) * smooth(.4, .46, vn(x / 24 + 14, z / 24)); return [lerp(h, 2.2, ice), ice, ice > .05 ? 0 : smooth(.58, .68, fbm(x / 14 + 9, z / 14 + 2))] } },
  /* son savaş: ufak, yuvarlak bir zirve (R = yarıçap); yalnız yolculuğun sonunda açılır */
  { id: 'zirve', name: 'Zirve', R: 36, hor: 0xffa98c, zen: 0x2b2f86, sun: 0xffe0c0, hemi: 0xc0c4ff, gnd: 0x7a6ab0, cl: 0xffc2b4, sd: [-.55, .4, .55], a: 0xeef0ff, b: 0xc9cff2, g1: 0x9a8fd0, g2: 0xc6b8ee, s: [0xe6e4ff, 0x8f8ad0, 0x585494], tint: [1.35, .4, .9], glow: 0, bpm: 272, met: [2, 2, 2, 2, 3], seed: 88,
    gen(x, z) { const q = hypot(x, z) + (vn(x / 5, z / 5) - .5) * 3, top = 14 + fbm(x / 16, z / 16) * 1.3, ice = smooth(.56, .62, vn(x / 11 + 14, z / 11)) * (1 - smooth(28, 32, q)); return [lerp(top, -6 + fbm(x / 14, z / 14) * 7, smooth(39, 50, q)), ice, 0] } }
];
/* haritadan başlanabilen harita sayısı, yolculuğun sırası (3 harita + zirve) */
const PLAY = 4, SEQ = [0, 1, 2, 4];
let M = MAPS[0];
const gi = (i, j) => HM[clamp(j, 0, N) * (N + 1) + clamp(i, 0, N)];
function H(x, z) { const u = clamp((x / SZ + .5) * N, 0, N - .001), v = clamp((z / SZ + .5) * N, 0, N - .001), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * (N + 1) + i; return (HM[k] * (1 - a) + HM[k + 1] * a) * (1 - b) + (HM[k + N + 1] * (1 - a) + HM[k + N + 2] * a) * b }
/* oyun alanının sınırı: açık haritada köşeleri yuvarlak kare, zirvede daire. Kayalık duvar sınırın hemen dışında başlar */
const edge = (x, z) => max(abs(x), abs(z), hypot(x, z) * .9) / (SZ / 2);
const hem = (x, z, k) => { const l = M.R ? M.R - (.435 - k) * 60 : SZ * (k - .035); if (!M.R) { x = clamp(x, -l, l); z = clamp(z, -l, l) } const q = hypot(x, z), m = M.R ? l : l / .9; return q > m ? [x / q * m, z / q * m] : [x, z] };
const mask = (x, z, c) => AX[(clamp(round((z / SZ + .5) * N), 0, N) * (N + 1) + clamp(round((x / SZ + .5) * N), 0, N)) * 3 + c];
const grad = (x, z) => [(H(x + .6, z) - H(x - .6, z)) / 1.2, (H(x, z + .6) - H(x, z - .6)) / 1.2];

const htex = new T.DataTexture(new Uint16Array((N + 1) ** 2 * 4), N + 1, N + 1, T.RGBAFormat, T.HalfFloatType); htex.minFilter = htex.magFilter = T.LinearFilter;
const U = { uH: { value: htex }, uN: { value: noiseTex }, uT: { value: 0 }, uP: { value: V() }, uA: { value: new T.Color() }, uB: { value: new T.Color() }, uG1: { value: new T.Color() }, uG2: { value: new T.Color() }, uS1: { value: new T.Color() }, uS2: { value: new T.Color() }, uS3: { value: new T.Color() }, uM: { value: 0 } };
const GLH = `uniform sampler2D uH;vec4 hm(vec2 p){return texture2D(uH,(p/${SZ}.+.5)*${(N / (N + 1)).toFixed(6)}+${(.5 / (N + 1)).toFixed(6)});}\n`;

/* ── Malzemeler ── */
const LIMB = `attribute vec2 aL;attribute vec2 iA;varying float vF;\n`, LIMBV = `vF=iA.y;if(aL.x!=0.){float s_=sin(iA.x+(aL.x>0.?0.:3.1416))*.95*min(1.,abs(aL.x));float c_=cos(s_);s_=sin(s_);vec2 q_=vec2(transformed.y-aL.y,transformed.z);transformed.y=aL.y+q_.x*c_-q_.y*s_;transformed.z=q_.x*s_+q_.y*c_;}`;
function toon(o = {}, inst = false, rim = .3) {
  const m = new T.MeshToonMaterial({ vertexColors: true, gradientMap: ramp, ...o });
  m.onBeforeCompile = s => { if (inst) { s.vertexShader = LIMB + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n' + LIMBV); s.fragmentShader = 'varying float vF;\n' + s.fragmentShader } s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', `float rr=pow(1.-clamp(dot(normalize(vNormal),normalize(vViewPosition)),0.,1.),3.);outgoingLight+=rr*${rim.toFixed(2)}*(diffuseColor.rgb+.25);${inst ? 'outgoingLight=mix(outgoingLight,vec3(1.),clamp(vF,0.,1.));' : ''}\n#include <opaque_fragment>`) };
  m.customProgramCacheKey = () => 't' + inst + rim; return m
}
function outl(w, inst) { const m = new T.MeshBasicMaterial({ color: 0x2a1836, side: T.BackSide }); m.onBeforeCompile = s => { s.vertexShader = (inst ? LIMB : '') + s.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\ntransformed+=normal*${w.toFixed(3)};` + (inst ? LIMBV : '')) }; m.customProgramCacheKey = () => 'o' + w + inst; return m }
/* Kahramanın önüne giren manzara delinir, sürü hep görünür */
const HS = { value: new T.Vector4(0, 0, 1, 0) }, CUT = `{float vd=1./gl_FragCoord.w;if(vd<uHs.w-1.2){float r=length(gl_FragCoord.xy-uHs.xy)/uHs.z;float n=fract(52.98*fract(dot(floor(gl_FragCoord.xy),vec2(.0671,.00584))));if(r<.75+n*.35)discard;}}`;
const cutout = m => { const b = m.onBeforeCompile, k = m.customProgramCacheKey(); m.onBeforeCompile = s => { b(s); s.uniforms.uHs = HS; s.fragmentShader = 'uniform vec4 uHs;\n' + s.fragmentShader.replace('void main() {', 'void main() {\n' + CUT) }; m.customProgramCacheKey = () => k + 'c'; return m };
const TOON = cutout(toon()), TI = cutout(toon({}, true)), OI = cutout(outl(.045, true)), OS = cutout(outl(.06, false)), OH = outl(.032, false);

/* ── Geometri kiti: +Y yukarı, +Z ileri ── */
let HUE = 0; const HSL = {}; const C = new T.Color(), E = new T.Euler(), Q = new T.Quaternion(), M4 = new T.Matrix4();
/* Renk yüzey başına verilir, kenarlar keskin kalır */
function P3(g, c, limb = 0, piv = 0) { const q = g.index ? 6 : 3; if (g.index) g = g.toNonIndexed(); const p = g.attributes.position, n = p.count, a = new Float32Array(n * 3), l = new Float32Array(n * 2); for (let i = 0; i < n; i += q) { const m = min(q, n - i); let x = 0, y = 0, z = 0; for (let j = 0; j < m; j++) { x += p.getX(i + j) / m; y += p.getY(i + j) / m; z += p.getZ(i + j) / m } C.set(typeof c === 'function' ? c(x, y, z) : c); if (HUE) { C.getHSL(HSL); if (HSL.s > .42 && (HSL.h < .035 || HSL.h > .125)) C.setHSL((HSL.h + HUE) % 1, HSL.s, HSL.l) } for (let j = i; j < i + m; j++) { a.set([C.r, C.g, C.b], j * 3); l[j * 2] = limb; l[j * 2 + 1] = piv } } g.setAttribute('color', new T.BufferAttribute(a, 3)); g.setAttribute('aL', new T.BufferAttribute(l, 2)); return g }
const at = (g, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0, sx = 1, sy = sx, sz = sx) => g.applyMatrix4(M4.compose(V(x, y, z), Q.setFromEuler(E.set(rx, ry, rz)), V(sx, sy, sz)));
function merge(gs) { gs = gs.flat(9).map(g => g.index ? g.toNonIndexed() : g); const n = gs.reduce((s, g) => s + g.attributes.position.count, 0), o = new T.BufferGeometry(); for (const [k, w] of [['position', 3], ['normal', 3], ['color', 3], ['aL', 2]]) { const a = new Float32Array(n * w); let i = 0; for (const g of gs) { a.set(g.attributes[k].array, i); i += g.attributes[k].array.length } o.setAttribute(k, new T.BufferAttribute(a, w)) } return o }
function rbox(w, h, d, r, s = 2) { const g = new T.BoxGeometry(w, h, d, s, s, s), p = g.attributes.position, nn = g.attributes.normal, v = V(), c = V(); for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i); c.set(clamp(v.x, r - w / 2, w / 2 - r), clamp(v.y, r - h / 2, h / 2 - r), clamp(v.z, r - d / 2, d / 2 - r)); v.sub(c); if (v.lengthSq() < 1e-9) v.fromBufferAttribute(nn, i); v.normalize(); nn.setXYZ(i, v.x, v.y, v.z); c.addScaledVector(v, r); p.setXYZ(i, c.x, c.y, c.z) } return g }
const ball = (r, s = 12) => new T.SphereGeometry(r, s, max(6, s * .7 | 0)), cyl = (a, b, h, s = 12, o = false) => new T.CylinderGeometry(a, b, h, s, 1, o), cone = (r, h, s = 12) => new T.ConeGeometry(r, h, s), tor = (r, t, a = 8, b = 20, arc = TAU) => new T.TorusGeometry(r, t, a, b, arc), ico = (r, d = 1) => new T.IcosahedronGeometry(r, d);
const lathe = (pts, s = 20, n = 0) => new T.LatheGeometry(n ? new T.SplineCurve(pts.map(p => new T.Vector2(...p))).getPoints(n).map(p => (p.x = max(p.x, 0), p)) : pts.map(p => new T.Vector2(...p)), s);
const tube = (pts, r, n = 14, s = 8, taper = 0) => { const c = new T.CatmullRomCurve3(pts.map(p => V(...p))), g = new T.TubeGeometry(c, n, r, s); if (taper) { const p = g.attributes.position, v = V(), q = V(); for (let i = 0; i < p.count; i++) { const k = floor(i / (s + 1)) / n; c.getPointAt(min(1, k), q); v.fromBufferAttribute(p, i).sub(q).multiplyScalar(1 - k * taper).add(q); p.setXYZ(i, v.x, v.y, v.z) } } return g };

/* Tek çağrıda çok nesne */
const batches = [];
class Batch {
  constructor(g, cap, o = {}) { this.m = new T.InstancedMesh(g, o.mat || TI, cap); this.m.instanceColor = new T.InstancedBufferAttribute(new Float32Array(cap * 3).fill(1), 3); this.i = new T.InstancedBufferAttribute(new Float32Array(cap * 2), 2); g.setAttribute('iA', this.i); this.a = this.m.instanceMatrix.array; this.c = this.m.instanceColor.array; this.cap = cap; this.n = 0; this.m.frustumCulled = false; this.m.castShadow = o.sh !== false; scene.add(this.m); if (o.ol !== false) { this.o = new T.InstancedMesh(g, OI, cap); this.o.instanceMatrix = this.m.instanceMatrix; this.o.frustumCulled = false; scene.add(this.o) } batches.push(this); this.end() }
  push(x, y, z, yaw, sx = 1, sy = sx, sz = sx, pit = 0, rol = 0, r = 1, g = r, b = r, ph = 0, fl = 0) {
    if (this.n >= this.cap) return; const i = this.n * 16, a = this.a, cy = cos(yaw), s1 = sin(yaw); let cx = 1, s2 = 0, cz = 1, s3 = 0; if (pit) { cx = cos(pit); s2 = sin(pit) } if (rol) { cz = cos(rol); s3 = sin(rol) }
    a[i] = (cy * cz + s1 * s2 * s3) * sx; a[i + 1] = cx * s3 * sx; a[i + 2] = (-s1 * cz + cy * s2 * s3) * sx; a[i + 3] = 0; a[i + 4] = (-cy * s3 + s1 * s2 * cz) * sy; a[i + 5] = cx * cz * sy; a[i + 6] = (s1 * s3 + cy * s2 * cz) * sy; a[i + 7] = 0; a[i + 8] = s1 * cx * sz; a[i + 9] = -s2 * sz; a[i + 10] = cy * cx * sz; a[i + 11] = 0; a[i + 12] = x; a[i + 13] = y; a[i + 14] = z; a[i + 15] = 1;
    const j = this.n * 3; this.c[j] = r; this.c[j + 1] = g; this.c[j + 2] = b; this.i.array[this.n * 2] = ph; this.i.array[this.n * 2 + 1] = fl; this.n++
  }
  end() { this.m.count = this.n; this.m.visible = this.n > 0; if (this.o) { this.o.count = this.n; this.o.visible = this.n > 0 && QL > 0 } if (this.n) { this.m.instanceMatrix.needsUpdate = this.m.instanceColor.needsUpdate = this.i.needsUpdate = true } this.n = 0 }
}
let QL = 2;

/* ── Zemin ── */
const GMAT = new T.MeshToonMaterial({ gradientMap: ramp });
const GCOL = `uniform sampler2D uN;uniform vec3 uA,uB,uG1,uG2,uS1,uS2,uS3;uniform float uT,uM;
vec3 grassC(vec2 p){float n=texture2D(uN,p*.021).r;return mix(uG1,uG2,smoothstep(.42,.6,n));}
vec3 groundC(vec3 w,vec3 n,vec4 d,out float em){em=0.;vec4 t1=texture2D(uN,w.xz*.013),t2=texture2D(uN,w.xz*.083);float a=t1.r,b=t2.g;
vec3 c=mix(uA,uB,smoothstep(.46,.54,a+(b-.5)*.35));c*=.93+.14*smoothstep(.45,.62,t2.b*.5+b*.5);
float g=smoothstep(.45,.55,d.z+(b-.5)*.7);c=mix(c,mix(uG1,uG2,smoothstep(.42,.6,texture2D(uN,w.xz*.021).r))*(.86+.2*smoothstep(.4,.6,b)),g);
float sl=1.-n.y,cl=smoothstep(.2,.3,sl+(b-.5)*.12);
if(cl>.004){float s=fract(d.w*.66+(a-.5)*3.+(b-.5)*.25);vec3 r=s<.42?uS1:s<.74?uS2:uS3;c=mix(c,r*(.94+.12*step(.5,t2.r)),cl);}
float hi=smoothstep(.1,.19,sl)*(1.-smoothstep(.2,.26,sl));c=mix(c,uS1*1.05,hi*.55*(1.-g));
if(d.y>.02){
if(uM>1.5){float l=smoothstep(.35,.6,d.y);vec2 q=w.xz*.05+vec2(uT*.012,uT*.02);float k=textureLod(uN,q+textureLod(uN,w.xz*.07-uT*.01,1.).rg*.25,1.).r;vec3 v=mix(vec3(.95,.13,.03),vec3(1.,.5,.06),smoothstep(.5,.6,k));v=mix(v,vec3(1.,.83,.3),smoothstep(.635,.65,k));v=mix(v,vec3(.3,.05,.1),1.-smoothstep(.45,.48,k));c=mix(c,vec3(.12,.05,.1),smoothstep(.05,.35,d.y)*(1.-l));c=mix(c,v,l);em=l*smoothstep(.45,.5,k);}
else if(uM>.75){float l=smoothstep(.45,.55,d.y);float k=textureLod(uN,w.xz*.06,.5).g,k2=textureLod(uN,w.xz*.045+.4,1.).r;vec3 v=mix(vec3(.55,.82,.95),vec3(.78,.93,1.),smoothstep(.45,.55,k2));v=mix(v,vec3(1.),(1.-smoothstep(.0,.014,abs(k-.5)))*.75);c=mix(c,vec3(1.),smoothstep(.1,.4,d.y)*(1.-l));c=mix(c,v,l);}
else if(uM>.4){float l=smoothstep(.45,.55,d.y);float k=textureLod(uN,w.xz*.09+vec2(uT*.018,-uT*.012),.5).g*.5+textureLod(uN,w.xz*.12-vec2(uT*.014,uT*.02),.5).g*.5;vec3 v=mix(vec3(.42,.9,.9),vec3(.05,.6,.75),smoothstep(.5,1.,d.y));v+=smoothstep(.02,.0,abs(k-.52))*.4;c=mix(c,vec3(1.),smoothstep(.12,.4,d.y)*(1.-l)*.8);c=mix(c,v,l);}}
return c;}\n`;
GMAT.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.vertexShader = 'varying vec3 vW,vN;\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\nvW=position;vN=normal;'); s.fragmentShader = 'varying vec3 vW,vN;\n' + GLH + GCOL + s.fragmentShader.replace('#include <color_fragment>', 'float em_;vec4 hd=hm(vW.xz);diffuseColor.rgb=groundC(vW,normalize(vN),hd,em_);').replace('#include <opaque_fragment>', 'outgoingLight=mix(outgoingLight,diffuseColor.rgb*1.25,em_);\n#include <opaque_fragment>') };

/* ── Çimen: oyuncunun etrafında sarılan otlar ── */
const GN = 15000, grassG = new T.InstancedBufferGeometry();
{ const p = [], n = [], t = []; for (let k = 0; k < 4; k++) { const a = k * 1.57 + .3, r = .1 + k * .035, x = cos(a) * r, z = sin(a) * r, w = .045, h = .5 + (k % 3) * .16, l = .14; p.push(x - w * sin(a), 0, z + w * cos(a), x + w * sin(a), 0, z - w * cos(a), x + cos(a) * l, h, z + sin(a) * l); t.push(0, 0, 1); for (let i = 0; i < 3; i++)n.push(0, 1, 0) } grassG.setAttribute('position', new T.Float32BufferAttribute(p, 3)); grassG.setAttribute('normal', new T.Float32BufferAttribute(n, 3)); grassG.setAttribute('aT', new T.Float32BufferAttribute(t, 1)); const r = seeded(3); grassG.setAttribute('aG', new T.InstancedBufferAttribute(Float32Array.from({ length: GN * 4 }, r), 4)); grassG.instanceCount = GN }
const grassM = new T.MeshLambertMaterial({ side: T.DoubleSide });
grassM.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.vertexShader = 'attribute float aT;attribute vec4 aG;varying float vT;varying vec2 vX;uniform vec3 uP;uniform float uT;uniform sampler2D uN;\n' + GLH + s.vertexShader.replace('#include <begin_vertex>', `const float L=58.;vec2 c=mod(aG.xy*L-uP.xz,L)-L*.5;float ed=1.-smoothstep(L*.36,L*.5,length(c));vec2 g=c+uP.xz;vec4 d=hm(g);float b=texture2D(uN,g*.083).g;float on=smoothstep(.5,.62,d.z+(b-.5)*.7)*step(d.y,.05);float s=on*ed*(.75+aG.z*.85)*step(aG.w*.9,on);float an=aG.w*6.28;mat2 r=mat2(cos(an),sin(an),-sin(an),cos(an));vec3 transformed=position*s;transformed.xz=r*transformed.xz;float wd=texture2D(uN,g*.012+uT*.03).r-.5;transformed.xz+=vec2(.9,.5)*wd*aT*s*1.4;vec2 pd=g-uP.xz;float pl=length(pd);transformed.xz+=pd/max(pl,.1)*aT*s*.7*(1.-smoothstep(.5,1.9,pl));transformed.y*=1.-.5*(1.-smoothstep(.4,1.4,pl));transformed+=vec3(g.x,d.x-.04,g.y);vT=aT;vX=g;`); s.fragmentShader = 'varying float vT;varying vec2 vX;\n' + GLH + GCOL + s.fragmentShader.replace('#include <color_fragment>', 'diffuseColor.rgb=grassC(vX)*mix(.78,1.28,vT)+vec3(.05,.05,0.)*vT;').replace('#include <normal_fragment_begin>', '#include <normal_fragment_begin>\nnormal=normalize((viewMatrix*vec4(0.,1.,0.,0.)).xyz);') };
const grass = new T.Mesh(grassG, grassM); grass.frustumCulled = false; grass.receiveShadow = true; grass.renderOrder = 4; scene.add(grass);

/* ── Zemine yapışan daireler ── */
class Decals {
  constructor(cap, seg, rad) {
    const g = new T.InstancedBufferGeometry(), v = [], ix = []; for (let j = 0; j <= rad; j++) for (let i = 0; i <= seg; i++)v.push(i / seg * TAU, j / rad, 0); for (let j = 0; j < rad; j++) for (let i = 0; i < seg; i++) { const a = j * (seg + 1) + i, b = a + seg + 1; ix.push(a, b, a + 1, a + 1, b, b + 1) } g.setAttribute('position', new T.Float32BufferAttribute(v, 3)); g.setIndex(ix); this.cap = cap; this.n = 0; this.g = g;
    const mk = (k, s) => { const a = new T.InstancedBufferAttribute(new Float32Array(cap * s), s); a.setUsage(T.DynamicDrawUsage); g.setAttribute(k, a); return a }; this.C = mk('aC', 2); this.R = mk('aR', 3); this.K = mk('aK', 4);
    this.m = new T.Mesh(g, new T.ShaderMaterial({ uniforms: { uH: U.uH }, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, side: T.DoubleSide, vertexShader: GLH + `attribute vec2 aC;attribute vec3 aR;attribute vec4 aK;varying vec4 vK;varying vec3 vS;void main(){vec2 p=aC+vec2(cos(position.x),sin(position.x))*mix(aR.x,aR.y,position.y);vK=aK;vS=vec3(position.y,aR.z,aR.x);gl_Position=projectionMatrix*viewMatrix*vec4(p.x,hm(p).x+.1,p.y,1.);}`, fragmentShader: `varying vec4 vK;varying vec3 vS;void main(){float a=1.-smoothstep(1.-vS.y,1.,vS.x);if(vS.z>.01)a*=smoothstep(0.,vS.y,vS.x);gl_FragColor=vec4(vK.rgb,vK.a*a);\n#include <colorspace_fragment>\n}` })); this.m.frustumCulled = false; this.m.renderOrder = 1; scene.add(this.m)
  }
  push(x, z, r0, r1, soft, hex, al) { if (this.n >= this.cap) return; const i = this.n++; C.set(hex); this.C.setXY(i, x, z); this.R.setXYZ(i, r0, r1, soft); this.K.setXYZW(i, C.r, C.g, C.b, al) }
  end() { this.g.instanceCount = this.n; this.m.visible = this.n > 0; this.C.needsUpdate = this.R.needsUpdate = this.K.needsUpdate = true; this.n = 0 }
}
const shad = new Decals(420, 12, 1), deco = new Decals(170, 40, 4);

/* ── Parçacıklar ── */
const PN = 1100, pt = { i: 0, l: new Float32Array(PN), L: new Float32Array(PN).fill(1), v: new Float32Array(PN * 3), g: new Float32Array(PN), s: new Float32Array(PN), gr: new Float32Array(PN), a: new Float32Array(PN) }, pg = new T.BufferGeometry(), pP = new T.BufferAttribute(new Float32Array(PN * 3), 3), pC = new T.BufferAttribute(new Float32Array(PN * 4), 4), pS = new T.BufferAttribute(new Float32Array(PN), 1);
pg.setAttribute('position', pP); pg.setAttribute('aK', pC); pg.setAttribute('aS', pS);
const pm = new T.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { uH: { value: 800 } }, vertexShader: `attribute vec4 aK;attribute float aS;varying vec4 vK;uniform float uH;void main(){vK=aK;vec4 p=modelViewMatrix*vec4(position,1.);gl_Position=projectionMatrix*p;gl_PointSize=min(aS*uH/-p.z,uH*.11);if(-p.z<3.)gl_PointSize=0.;}`, fragmentShader: `varying vec4 vK;void main(){vec2 q=gl_PointCoord*2.-1.;float r=dot(q,q);if(r>1.||vK.a<.01)discard;float s=smoothstep(.25,.95,length(q-vec2(-.25,-.35))*.8);gl_FragColor=vec4(mix(vK.rgb,vK.rgb*.75,s),vK.a*(1.-smoothstep(.8,1.,r)));\n#include <colorspace_fragment>\n}` });
const pts = new T.Points(pg, pm); pts.frustumCulled = false; pts.renderOrder = 3; scene.add(pts);
function puff(x, y, z, vx, vy, vz, life, size, hex, al = 1, grav = 0, grow = 0) { const i = pt.i = (pt.i + 1) % PN; C.set(hex); pP.setXYZ(i, x, y, z); pt.v[i * 3] = vx; pt.v[i * 3 + 1] = vy; pt.v[i * 3 + 2] = vz; pt.l[i] = pt.L[i] = life; pt.g[i] = grav; pt.s[i] = size; pt.gr[i] = grow; pt.a[i] = al; pC.setXYZW(i, C.r, C.g, C.b, al) }
function burst(x, y, z, n, hex, spd, size, life = .5, up = 3, grav = 14, grow = 0) { if (QL < 1) n = Math.ceil(n * .5); for (let i = 0; i < n; i++) { const a = random() * TAU, u = rnd(-.4, 1), s = spd * rnd(.35, 1); puff(x, y, z, cos(a) * s, u * s * .6 + up * rnd(.4, 1), sin(a) * s, life * rnd(.6, 1.2), size * rnd(.6, 1.25), hex, 1, grav, grow) } }
function stepParts(dt) { const p = pP.array, v = pt.v; for (let i = 0; i < PN; i++) { if (pt.l[i] <= 0) { pS.array[i] = 0; continue } pt.l[i] -= dt; const j = i * 3, k = max(0, pt.l[i] / pt.L[i]); v[j + 1] -= pt.g[i] * dt; p[j] += v[j] * dt; p[j + 1] += v[j + 1] * dt; p[j + 2] += v[j + 2] * dt; pS.array[i] = pt.s[i] * (pt.gr[i] ? 1 + (1 - k) * pt.gr[i] : .25 + .75 * k); pC.array[i * 4 + 3] = pt.a[i] * min(1, k * 2) } pP.needsUpdate = pC.needsUpdate = pS.needsUpdate = true }

/* ── Gökyüzü ── */
const sU = { uH: { value: new T.Color() }, uZ: { value: new T.Color() }, uC: { value: new T.Color() }, uS: { value: V() }, uN: { value: noiseTex }, uT: U.uT, uK: { value: 0 } };
const sky = new T.Mesh(new T.SphereGeometry(700, 32, 20), new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, uniforms: sU, vertexShader: `varying vec3 v;void main(){v=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`, fragmentShader: `varying vec3 v;uniform vec3 uH,uZ,uC,uS;uniform sampler2D uN;uniform float uT,uK;void main(){vec3 d=normalize(v);float y=max(d.y,0.);vec3 c=mix(uH,uZ,pow(smoothstep(0.,.75,y),.75));float s=dot(d,normalize(uS));vec3 sc=mix(vec3(1.,.93,.7),vec3(1.,.9,.95),uK);c+=sc*(pow(max(s,0.),18.)*.3);c=mix(c,sc,smoothstep(.9965,.9975,s));vec2 q=d.xz/(y+.22);float n=texture2D(uN,q*.075+uT*.0016).r,m=texture2D(uN,q*.21-uT*.002).g;float k=n+(m-.5)*.22;float f=smoothstep(.02,.16,d.y);c=mix(c,mix(uC,uH,.42),smoothstep(.555,.57,k)*f*.9);c=mix(c,uC,smoothstep(.6,.612,k)*f*.95);if(uK>.5){vec3 g=d*60.;vec3 o=fract(g)-.5;float h=fract(sin(dot(floor(g),vec3(12.9,78.2,37.7)))*43758.5);c+=step(.97,h)*smoothstep(.17,.03,length(o))*smoothstep(.15,.5,d.y)*(1.-smoothstep(.55,.58,k));}gl_FragColor=vec4(c,1.);\n#include <colorspace_fragment>\n}` })); sky.renderOrder = 9; /* en son: yalnız boş kalan pikseller */ sky.frustumCulled = false; scene.add(sky);
