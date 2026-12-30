import React from 'react';
import type {K} from './kieu';
import {Html5Audio, Img, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {at, BODY, C, F, HEAD, ip, LINES, MONO, pop, SCENES} from './base';
import {OFF, SIZE, STEPS} from './lesson/buoc';
const W = 1720, H = 784, X = 100, Y = 158;
type E = K & {f: number; line: string};
const EV: Record<string, E[]> = {}, SHOTS: Record<string, string[]> = {};
for (const s of SCENES) { const a: E[] = []; for (const l of s.lines) for (const k of STEPS[l.id]?.k ?? []) a.push({...k, f: Math.max(0, k.e !== undefined ? l.from - s.from + l.len - Math.round(k.e * F) : at(l.id, k.p ?? 0)), line: l.id}); a.sort((x, y) => x.f - y.f); EV[s.id] = a; SHOTS[s.id] = [...new Set(a.map((k) => k.shot).filter(Boolean) as string[])]; }
const last = <T,>(a: E[], f: number, g: (e: E) => T | undefined): [T | undefined, number, T | undefined] => { let v: T | undefined, p: T | undefined, t = 0; for (const e of a) { if (e.f > f) break; const x = g(e); if (x !== undefined) { p = v; v = x; t = e.f; } } return [v, t, p]; };
export const Demo: React.FC<{scene: string}> = ({scene}) => {
  const f = useCurrentFrame(), ev = EV[scene], sc = SCENES.find((s) => s.id === scene)!;
  const line = [...sc.lines].reverse().find((l) => f >= l.from - sc.from)!, st = STEPS[line.id];
  const [shot, shotT, prevShot] = last(ev, f, (e) => e.shot);
  // camera: nội suy mượt theo từng mốc
  // đổi ảnh kèm đổi khung nhìn thì cắt thẳng: trượt khung trên ảnh mới sẽ làm mất lề chữ trong lúc trượt
  const se = ev.filter((e) => e.shot && e.f <= f).pop(), pc = ev.filter((e) => e.cam && e !== se && e.f <= (se?.f ?? 0)).pop()?.cam, cut = !!(se?.cam && pc && se.cam.join() !== pc.join());
  let cam: number[] = ev.find((e) => e.cam)!.cam!.slice(); for (const e of ev) if (e.cam && e.f <= f) { const q = cut && e === se ? 1 : ip(f, e.f, e.f + 20); cam = cam.map((v, i) => v + (e.cam![i] - v) * q); }
  const same = !cut && prevShot && (OFF[prevShot] ?? [0, 0]).join() === (OFF[shot!] ?? [0, 0]).join();
  if (!same) { const ce = [...ev].reverse().find((e) => e.cam && e.f <= f && e.f === shotT); if (ce && shotT > 0) cam = ce.cam!.slice(); }
  // con trỏ: tới nơi ĐÚNG lúc bấm (di chuyển trước đó 18 khung hình)
  let cur: number[] | null = null; for (const e of ev) if (e.cur) { if (!cur) cur = e.cur.slice(); else if (f > e.f - 20) { const q = ip(f, e.f - 20, e.f - 3); cur = cur.map((v, i) => v + (e.cur![i] - v) * q); } }
  const hideT = Math.max(-1, ...ev.filter((e) => e.hide && e.f <= f).map((e) => e.f)); const nextCur = ev.find((e) => e.cur && e.f > hideT); const showCur = cur && !(hideT >= 0 && (!nextCur || f < nextCur.f - 24));
  const click = ev.filter((e) => e.click && f >= e.f - 2 && f < e.f + 14).pop();
  const [box, boxT] = last(ev, f, (e) => e.box); const [fx] = last(ev, f, (e) => e.fx); const [n, nT] = last(ev, f, (e) => e.n); const [key, keyT] = last(ev, f, (e) => e.key);
  const z = W / cam[2], px = (x: number) => (x - cam[0]) * z, py = (y: number) => (y - cam[1]) * z;
  const im = (s: string, o = 1) => <Img key={s} src={staticFile(`s/${s}.png`)} style={{position: 'absolute', left: px((OFF[s] ?? [0, 0])[0]), top: py((OFF[s] ?? [0, 0])[1]), width: (SIZE[s] ?? SIZE['*'])[0] * z, height: (SIZE[s] ?? SIZE['*'])[1] * z, opacity: o}} />;
  const te = ev.filter((e) => e.shot && e.f <= f).pop(), ty = te?.type;
  const steps = [...new Set(sc.lines.map((l) => STEPS[l.id].t))], si = steps.indexOf(st.t);
  return (<>
    <div style={{position: 'absolute', left: X, right: X, top: 92, display: 'flex', alignItems: 'center', gap: 20}}>
      <div style={{fontFamily: HEAD, fontWeight: 800, fontSize: 44, color: C.ink, letterSpacing: -0.8}}>{st.t}</div>
      <div style={{flex: 1}} />{steps.length > 1 && <div style={{display: 'flex', gap: 8}}>{steps.map((s, i) => <div key={s} style={{width: i === si ? 54 : 26, height: 14, borderRadius: 9, background: i < si ? C.mint : i === si ? C.red : '#DCD3C4'}} />)}</div>}
    </div>
    <div style={{position: 'absolute', left: X, top: Y, width: W, height: H, borderRadius: 26, border: `4px solid ${C.ink}`, boxShadow: `9px 9px 0 ${C.ink}`, overflow: 'hidden', background: '#fff'}}>
      {SHOTS[scene].filter((s) => s !== shot && s !== prevShot).map((s) => <Img key={'p' + s} src={staticFile(`s/${s}.png`)} style={{position: 'absolute', width: 1, height: 1, opacity: 0}} />)}
      {same && f < shotT + 5 && im(prevShot!)}{im(shot!, same ? ip(f, shotT, shotT + 5) : 1)}
      {ty && ty.l.map(([lx, ly, lw, lh], i) => { const sum = ty.l.reduce((a, r) => a + r[2], 0), before = ty.l.slice(0, i).reduce((a, r) => a + r[2], 0), q = Math.min(1, Math.max(0, (((f - shotT) / ty.d) * sum - before) / lw)); return q >= 1 ? null : <React.Fragment key={'t' + i}><div style={{position: 'absolute', left: px(lx + lw * q), top: py(ly), width: lw * (1 - q) * z + 2, height: lh * z + 1, background: ty.bg ?? '#fff'}} />{q > 0 && <div style={{position: 'absolute', left: px(lx + lw * q), top: py(ly + 2), width: 4, height: (lh - 4) * z, background: C.ink}} />}</React.Fragment>; })}
      {(box ?? []).map((b, i) => { const c = b.c ?? C.red, q = pop(f, boxT + 1, 16), x = px(b.r[0]), y = py(b.r[1]), w = (b.r[2] - b.r[0]) * z, h = (b.r[3] - b.r[1]) * z, side = b.side ?? 'top';
        const isNew = i === box!.length - 1; const o = isNew ? ip(f, boxT, boxT + 6) : 1;
        const lab: React.CSSProperties = side === 'left' ? {right: W - 8 - x + 26, top: y + h / 2 - 32} : side === 'right' ? {left: x + w + 26, top: y + h / 2 - 32} : side === 'bottom' ? {left: x - 6, top: y + h + 18} : {left: x - 6, top: Math.max(6, y - 74)};
        return <React.Fragment key={i}><div style={{position: 'absolute', left: x - 6, top: y - 6, width: w + 12, height: h + 12, ...(b.nen ? {background: c, mixBlendMode: 'multiply' as const} : {border: `6px solid ${c}`}), borderRadius: b.nen ? 8 : 14, boxSizing: 'border-box', opacity: b.nen ? o * 0.75 : o, transform: `scale(${isNew ? 1.12 - 0.12 * q : 1})`}} />{b.t && <div style={{position: 'absolute', ...lab, background: c, color: '#fff', fontFamily: BODY, fontWeight: 700, fontSize: 34, padding: '8px 22px', borderRadius: 16, whiteSpace: 'nowrap', opacity: o}}>{b.t}</div>}</React.Fragment>; })}
      {showCur && <div style={{position: 'absolute', left: px(cur![0]), top: py(cur![1])}}>
        {click && [0, click.click === 2 ? 7 : -1].filter((d) => d >= 0).map((d) => <div key={d} style={{position: 'absolute', left: -50, top: -50, width: 100, height: 100, borderRadius: 60, border: `7px solid ${C.red}`, opacity: f < click.f + d ? 0 : 1 - ip(f, click.f + d, click.f + d + 12), transform: `scale(${ip(f, click.f + d, click.f + d + 12, 0.25, 1.1)})`}} />)}
        <svg width={62} height={74} viewBox="0 0 31 37" style={{position: 'absolute', left: -4, top: -3, filter: 'drop-shadow(0 4px 5px rgba(0,0,0,.35))'}}><path d="M2 2 L2 27 L8.5 21.5 L13 32 L18 30 L13.5 19.5 L22 19 Z" fill={C.ink} stroke="#fff" strokeWidth={2.4} strokeLinejoin="round" /></svg>
      </div>}
      {fx && <div style={{position: 'absolute', left: 0, right: 0, bottom: 30, display: 'flex', justifyContent: 'center'}}><div style={{background: '#fff', border: `4px solid ${C.ink}`, borderRadius: 24, boxShadow: '0 14px 34px rgba(27,27,47,.22)', padding: '20px 38px 18px', display: 'flex', alignItems: 'flex-start'}}>{fx.map(([t, c, note], i) => { const on = i < (n ?? 0), q = on ? (i === (n ?? 0) - 1 || i === (n ?? 0) - 2 ? ip(f, nT, nT + 7) : 1) : 0; return <div key={i} style={{textAlign: 'center', opacity: q}}><div style={{fontFamily: MONO, fontWeight: 800, fontSize: fx.length > 7 || fx.map((t) => t[0]).join('').length > 30 ? 52 : 66, color: c, whiteSpace: 'pre', lineHeight: 1.1, borderBottom: note ? `6px solid ${c}` : '6px solid transparent'}}>{t}</div><div style={{fontFamily: BODY, fontWeight: 700, fontSize: 28, color: c, whiteSpace: 'nowrap', height: 40, marginTop: 6, padding: '0 6px'}}>{note ?? ''}</div></div>; })}</div></div>}
      {key && <div style={{position: 'absolute', right: 40, top: 36, transform: `translateY(${f < keyT + 10 ? ip(f, keyT + 3, keyT + 7) * 8 : 0}px)`, opacity: ip(f, keyT, keyT + 4), background: C.yellow, border: `4px solid ${C.ink}`, borderRadius: 20, boxShadow: `0 ${f > keyT + 3 && f < keyT + 10 ? 3 : 10}px 0 ${C.ink}`, padding: '14px 36px', fontFamily: HEAD, fontWeight: 800, fontSize: 46, color: C.ink}}>{key}</div>}
    </div>
    {ev.filter((e) => e.click).map((e, i) => <Sequence key={i} from={e.f} durationInFrames={12}><Html5Audio src={staticFile('click.wav')} volume={0.35} /></Sequence>)}
  </>);
};
