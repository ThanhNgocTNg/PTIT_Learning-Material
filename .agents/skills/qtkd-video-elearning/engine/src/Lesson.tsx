import React from 'react';
import {AbsoluteFill, Html5Audio, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {BAI, isFull as full, Bg, Caption, ip, LINES, SCENES, Top} from './base';
import {Demo} from './demo';
import {Bia, ChuyenPhan, GhiNho, Ket, LuyenTap} from './khung';
import {CANH, HINH_LUYEN_TAP} from './lesson/canh';
import {STEPS} from './lesson/buoc';
const part = (id: string) => BAI.phan.findIndex((p) => p.canh === id) + 1;
// Cảnh riêng của bài khai trong canh.tsx; cảnh có bước thao tác trong buoc.tsx tự thành cảnh demo.
const pick = (id: string, lines: {id: string}[]): React.ReactNode => {
  if (CANH[id]) return CANH[id];
  if (id === 'bia') return <Bia />; if (id === 'ket') return <Ket />; if (id === 'nho') return <GhiNho scene={id} />; if (id === 'luyen') return <LuyenTap scene={id} hinh={HINH_LUYEN_TAP} />;
  if (part(id)) return <ChuyenPhan n={part(id)} />;
  if (lines.every((l) => STEPS[l.id])) return <Demo scene={id} />;
  throw new Error(`Cảnh "${id}" chưa có hình: thêm vào canh.tsx, hoặc thêm bước cho mọi câu của cảnh vào buoc.tsx`);
};
const In: React.FC<{children: React.ReactNode; f0: boolean}> = ({children, f0}) => { const f = useCurrentFrame(); return <AbsoluteFill style={{opacity: f0 ? 1 : ip(f, 0, 7), transform: `translateX(${f0 ? 0 : (1 - ip(f, 0, 12)) * 50}px)`}}>{children}</AbsoluteFill>; };
export const Lesson: React.FC = () => <AbsoluteFill><Bg />{SCENES.map((s) => <Sequence key={s.id} from={s.from} durationInFrames={s.len} name={s.id}>{!full(s.id) && <Top scene={s.id} />}<In f0={full(s.id)}>{pick(s.id, s.lines)}</In></Sequence>)}{LINES.map((l) => <Sequence key={l.id} from={l.from} durationInFrames={l.len}><Html5Audio src={staticFile(`v/${l.id}.wav`)} /></Sequence>)}<Caption /></AbsoluteFill>;
