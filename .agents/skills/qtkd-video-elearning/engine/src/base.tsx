import React from 'react';
import {AbsoluteFill, Img, Easing, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import RAW from './lesson/lines.json';
import BAI from './lesson/bai.json';
export {BAI};
export const F = 30;
export const C = {ink: '#1B1B2F', sub: '#5A5A72', bg: '#FFF9EF', white: '#fff', line: '#E9DFCF', red: '#E5202E', yellow: '#FFC93C', purple: '#7357F6', pink: '#F0427F', sky: '#1690E8', mint: '#0FA36B', orange: '#F47A00'};
/** Montserrat chỉ dùng cho slide theo mẫu RE (bìa, chuyển phần, kết) */
export const RE = 'MS';
export const HEAD = 'PJS', BODY = 'BVP', HAND = 'PH', MONO = 'PJS';
const LAT = 'U+0000-00FF,U+2000-206F,U+2190-21FF', VI = 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+1EA0-1EF9';
const hd = delayRender('fonts');
const fs: [string, string, string, string][] = [];
for (const [s, u] of [['latin', LAT], ['vietnamese', VI]]) {
  fs.push(['MS', `montserrat-${s}-wght-normal`, u, '100 900'], ['PJS', `plus-jakarta-sans-${s}-wght-normal`, u, '200 800'], ['BVP', `be-vietnam-pro-${s}-500-normal`, u, '500'], ['BVP', `be-vietnam-pro-${s}-700-normal`, u, '700'], ['PH', `patrick-hand-${s}-400-normal`, u, '400']);
}
Promise.all(fs.map(([f, k, u, w]) => new FontFace(f, `url(${staticFile(k + '.woff2')})`, {unicodeRange: u, weight: w}).load().then((x) => (document.fonts as unknown as {add: (y: FontFace) => void}).add(x)))).then(() => continueRender(hd));

export type Line = {scene: string; id: string; cap: string; dur: number; pause: number; from: number; len: number};
let acc = 0;
export const LINES: Line[] = (RAW as Omit<Line, 'from' | 'len'>[]).map((l) => { const len = Math.round((l.dur + l.pause) * F); const r = {...l, from: acc, len}; acc += len; return r; });
export const TOTAL = acc;
export const SCENES: {id: string; lines: Line[]; from: number; len: number}[] = [];
LINES.forEach((l) => { const s = SCENES[SCENES.length - 1]; if (s && s.id === l.scene) { s.lines.push(l); s.len += l.len; } else SCENES.push({id: l.scene, lines: [l], from: l.from, len: l.len}); });
/** frame (trong cảnh) khi câu `id` bắt đầu, cộng p phần độ dài lời */
export const at = (id: string, p = 0) => { const l = LINES.find((x) => x.id === id)!; const s = SCENES.find((x) => x.id === l.scene)!; return l.from - s.from + Math.round(l.dur * p * F); };

const cl = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const ip = (f: number, a: number, b: number, x = 0, y = 1) => interpolate(f, [a, b], [x, y], {...cl, easing: Easing.inOut(Easing.cubic)});
export const pop = (f: number, start: number, damping = 13) => (f < start ? 0 : spring({frame: f - start, fps: F, config: {damping, mass: 0.7}}));
export const Pop: React.FC<{s: number; x?: number; y?: number; w?: number; style?: React.CSSProperties; from?: 'up' | 'zoom' | 'left'; children?: React.ReactNode}> = ({s, x, y, w, style, from = 'up', children}) => {
  const f = useCurrentFrame(), p = pop(f, s), o = ip(f, s, s + 7);
  const tr = from === 'zoom' ? `scale(${0.6 + 0.4 * p})` : from === 'left' ? `translateX(${(1 - p) * -60}px)` : `translateY(${(1 - p) * 46}px)`;
  return <div style={{...(x !== undefined ? {position: 'absolute', left: x, top: y, width: w} : {}), opacity: o, transform: tr, ...style}}>{children}</div>;
};
export const Card: React.FC<{c?: string; bg?: string; style?: React.CSSProperties; children?: React.ReactNode}> = ({c = C.ink, bg = '#fff', style, children}) => <div style={{background: bg, border: `4px solid ${c}`, borderRadius: 30, boxShadow: `9px 9px 0 ${c}`, padding: '26px 34px', boxSizing: 'border-box', ...style}}>{children}</div>;
export const Hand: React.FC<{c?: string; size?: number; rot?: number; style?: React.CSSProperties; children?: React.ReactNode}> = ({c = C.red, size = 48, rot = -3, style, children}) => <div style={{fontFamily: HAND, fontSize: size, color: c, lineHeight: 1.12, transform: `rotate(${rot}deg)`, ...style}}>{children}</div>;
export const Title: React.FC<{children: React.ReactNode; s?: number}> = ({children, s = 0}) => <Pop s={s} x={110} y={112} w={1700}><div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 62, letterSpacing: -1.5, color: C.ink, lineHeight: 1.12}}>{children}</div></Pop>;
export const Mark: React.FC<{c?: string; children: React.ReactNode}> = ({c = C.yellow, children}) => <span style={{background: `linear-gradient(transparent 58%, ${c} 58%, ${c} 92%, transparent 92%)`, padding: '0 6px'}}>{children}</span>;
/** nét vẽ tay hiện dần */
export const Draw: React.FC<{d: string; s: number; dur?: number; c?: string; w?: number; dash?: string}> = ({d, s, dur = 14, c = C.red, w = 7}) => { const f = useCurrentFrame(); return <path d={d} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - ip(f, s, s + dur)} opacity={f < s ? 0 : 1} />; };
export const Svg: React.FC<{children: React.ReactNode}> = ({children}) => <svg style={{position: 'absolute', left: 0, top: 0}} width={1920} height={1080} viewBox="0 0 1920 1080">{children}</svg>;

export const Chip: React.FC<{c: string; size?: number; on?: boolean; children: React.ReactNode; style?: React.CSSProperties}> = ({c, size = 90, on = true, children, style}) => <span style={{display: 'inline-block', fontFamily: MONO, fontWeight: 800, fontSize: size, lineHeight: 1.1, color: on ? '#fff' : '#B9B3C4', background: on ? c : '#EFEAF5', borderRadius: size * 0.2, padding: `${size * 0.1}px ${size * 0.2}px`, ...style}}>{children}</span>;


export const abs = (x: number, y: number, w?: number, h?: number): React.CSSProperties => ({position: 'absolute', left: x, top: y, width: w, height: h});
export const T: React.FC<{size?: number; c?: string; b?: boolean; style?: React.CSSProperties; children?: React.ReactNode}> = ({size = 36, c = C.ink, b, style, children}) => <div style={{fontFamily: BODY, fontWeight: b ? 700 : 500, fontSize: size, color: c, lineHeight: 1.36, ...style}}>{children}</div>;
export const H: React.FC<{size?: number; c?: string; style?: React.CSSProperties; children?: React.ReactNode}> = ({size = 48, c = C.ink, style, children}) => <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: size, color: c, lineHeight: 1.12, letterSpacing: -size * 0.02, ...style}}>{children}</div>;
export const Bg: React.FC<{tone?: string}> = ({tone = C.bg}) => { const f = useCurrentFrame(), d = Math.sin(f / 60) * 14; return <AbsoluteFill style={{background: tone}}><svg width={1920} height={1080}><defs><pattern id="dt" width={44} height={44} patternUnits="userSpaceOnUse"><circle cx={3} cy={3} r={2.6} fill="#E7DBC6" /></pattern></defs><rect width={1920} height={1080} fill="url(#dt)" /><circle cx={1850} cy={60 + d} r={190} fill="#FFE39B" opacity={0.75} /><circle cx={40} cy={1040 - d} r={210} fill="#D9D0FF" opacity={0.7} /></svg></AbsoluteFill>; };

/** slide theo mẫu RE chiếm cả khung: không có thanh trên và phụ đề (chữ trên slide đã nói đủ, tránh đè logo) */
export const isFull = (id: string) => id === 'bia' || id === 'ket' || BAI.phan.some((p) => p.canh === id);
/** số thứ tự phần của một cảnh: tăng mỗi khi đi qua cảnh chuyển phần khai trong bai.json */
export const partOf = (scene: string) => { let n = 0; for (const s of SCENES) { if (BAI.phan.some((p) => p.canh === s.id)) n++; if (s.id === scene) return n; } return n; };
export const Top: React.FC<{scene: string}> = ({scene}) => {
  const n = partOf(scene), done = BAI.canh_cuoi.includes(scene);
  return <div style={{position: 'absolute', left: 110, right: 110, top: 18, height: 58, display: 'flex', justifyContent: 'space-between', alignItems: 'center', fontFamily: HEAD}}>
    <Img src={staticFile('logo.png')} style={{height: 58}} />
    <div style={{display: 'flex', gap: 14}}>{BAI.phan.map(({ngan: t}, i) => { const cur = !done && n === i + 1, past = done || n > i + 1; return <div key={t} style={{fontWeight: 700, fontSize: 24, color: cur ? '#fff' : past ? C.mint : '#756F85', background: cur ? C.ink : '#fff', border: `3px solid ${cur ? C.ink : past ? C.mint : '#D8D0C2'}`, borderRadius: 99, padding: '6px 20px'}}>{i + 1}. {t}</div>; })}</div>
  </div>;
};
const split = (t: string) => { let a = [t]; for (const re of [/(?<=[.?!:]) (?=[^ ])/, /(?<=,) /]) a = a.flatMap((x) => (x.length > 72 ? x.split(re) : [x])); const o: string[] = []; for (const x of a) { if (o.length && (o[o.length - 1] + ' ' + x).length <= 72) o[o.length - 1] += ' ' + x; else o.push(x); } return o; };
export const Caption: React.FC = () => {
  const f = useCurrentFrame(), l = LINES.find((x) => f >= x.from && f < x.from + x.dur * F + 8); if (!l || isFull(l.scene)) return null;
  const a = split(l.cap), n = a.reduce((s, x) => s + x.length, 0); let q = l.from, cur = a[a.length - 1];
  for (const x of a) { const e = q + (x.length / n) * l.dur * F; if (f < e) { cur = x; break; } q = e; }
  return <div style={{position: 'absolute', left: 0, right: 0, bottom: 34, display: 'flex', justifyContent: 'center'}}><div style={{background: C.ink, color: '#fff', fontFamily: BODY, fontWeight: 500, fontSize: 36, lineHeight: 1.3, padding: '13px 34px', borderRadius: 22, maxWidth: 1660, textAlign: 'center'}}>{cur}</div></div>;
};
