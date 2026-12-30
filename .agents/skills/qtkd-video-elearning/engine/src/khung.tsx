// Các cảnh dùng chung cho mọi bài: bìa và chuyển phần theo mẫu RE, ghi nhớ, luyện tập, kết.
import React from 'react';
import {AbsoluteFill, Img, staticFile, useCurrentFrame} from 'remotion';
import {at, BAI, C, Card, H, HEAD, ip, Mark, Pop, RE, SCENES, T, Title} from './base';

export const Bia: React.FC = () => <AbsoluteFill style={{background: '#fff'}}><Img src={staticFile('re_bia.png')} style={{width: 1920, height: 1080}} />
  <Pop s={6} from="left" x={280} y={372} w={1180}>
    <div style={{fontFamily: RE, fontWeight: 500, fontSize: 82, color: '#C00000', lineHeight: 1.15}}>LESSON {BAI.lesson_so}:</div>
    <div style={{fontFamily: RE, fontWeight: 600, fontSize: BAI.lesson_ten.length > 40 ? 54 : 62, color: '#111', lineHeight: 1.25, marginTop: 14}}>{BAI.lesson_ten}</div></Pop>
  <Pop s={16} x={280} y={740} w={1180}><div style={{fontFamily: RE, fontWeight: 500, fontSize: 38, color: '#555'}}>Session {BAI.session_so}: {BAI.session_ten}</div></Pop></AbsoluteFill>;

export const ChuyenPhan: React.FC<{n: number}> = ({n}) => { const f = useCurrentFrame(); return <AbsoluteFill style={{clipPath: `inset(0 ${(1 - ip(f, 0, 14)) * 100}% 0 0)`}}><Img src={staticFile('re_phan.png')} style={{width: 1920, height: 1080}} /><Pop s={9} from="left" x={112} y={470} w={1430}><div style={{fontFamily: RE, fontWeight: 700, fontSize: 76, color: '#fff', lineHeight: 1.22}}>Phần {n}: {BAI.phan[n - 1].ten}</div></Pop></AbsoluteFill>; };

export const Ket: React.FC = () => <AbsoluteFill><Img src={staticFile('re_phan.png')} style={{width: 1920, height: 1080}} /><Pop s={5} from="left" x={112} y={430} w={1430}><div style={{fontFamily: RE, fontWeight: 700, fontSize: 84, color: '#fff', lineHeight: 1.22}}>Cảm ơn các bạn đã theo dõi</div><div style={{fontFamily: RE, fontWeight: 500, fontSize: 44, color: '#fff', marginTop: 24}}>Hẹn gặp lại trong các bài học tiếp theo</div></Pop></AbsoluteFill>;

/** "3 điều cần ghi nhớ": câu đầu của cảnh là câu dẫn, mỗi câu sau ứng với một ý trong bai.json */
export const GhiNho: React.FC<{scene: string}> = ({scene}) => { const ids = SCENES.find((s) => s.id === scene)!.lines.slice(1).map((l) => l.id), c = [C.red, C.purple, C.mint, C.sky];
  return <><Title>{BAI.ghi_nho.length} điều <Mark>cần ghi nhớ</Mark></Title>{BAI.ghi_nho.map(([a, b], i) => <Pop key={a} s={at(ids[i])} from="left" x={150} y={240 + i * 220} w={1620}><div style={{display: 'flex', alignItems: 'center', gap: 40, background: '#fff', border: `5px solid ${C.ink}`, borderRadius: 34, boxShadow: `9px 9px 0 ${C.ink}`, padding: '28px 40px'}}><div style={{width: 118, height: 118, borderRadius: 30, background: c[i], color: '#fff', fontFamily: HEAD, fontWeight: 800, fontSize: 70, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>{i + 1}</div><div><H size={52}>{a}</H><T size={38} c={C.sub} style={{marginTop: 6}}>{b}</T></div></div></Pop>)}</>; };

/** Đề bài thực hành: hiện đủ ngay từ đầu cảnh và đứng yên tới hết khoảng nghỉ cuối. bai.json luyen_tap = [nhãn, đề bài, ...yêu cầu] */
export const LuyenTap: React.FC<{hinh?: React.ReactNode}> = ({hinh}) => { const [a, b, ...yc] = BAI.luyen_tap; return <><Title>Thử thách <Mark>thực hành</Mark></Title><Pop s={4} x={150} y={225} w={hinh ? 1130 : 1620}><Card bg={C.yellow} style={{padding: '34px 46px'}}><T size={36} b>{a}</T><H size={54} style={{marginTop: 14, lineHeight: 1.22}}>{b}</H></Card></Pop>{hinh && <Pop s={8} from="zoom" x={1370} y={215} w={400}>{hinh}</Pop>}{yc.map((t, i) => <Pop key={t} s={12 + i * 6} x={150} y={540 + i * 116} w={1620}><div style={{display: 'flex', alignItems: 'center', gap: 26}}><div style={{width: 70, height: 70, borderRadius: 20, background: [C.red, C.purple, C.mint][i % 3], color: '#fff', fontFamily: HEAD, fontWeight: 800, fontSize: 40, lineHeight: '70px', textAlign: 'center', flexShrink: 0}}>{i + 1}</div><T size={40} b>{t}</T></div></Pop>)}</>; };
