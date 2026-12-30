// Các bước thao tác của demo. Toạ độ tính trên ảnh chụp gốc 1456 x 817 (vùng [170,0,1440,713] của trình duyệt).
import {C} from '../base';
import type {Steps} from '../kieu';
export const SIZE: Record<string, [number, number]> = {'*': [1456, 817]};
export const OFF: Record<string, [number, number]> = {};
// dòng chữ được gõ dần: y dòng đầu, rồi bề rộng thật của từng dòng (con nháy dừng đúng cuối chữ)
const Lh = 24.4, L = (y: number, ...w: number[]): [number, number, number, number][] => w.map((v, i) => [440, y - 12 + i * Lh, v, Lh]);
const G = C.mint, box: [number, number, number] = [400, 330, 660], SEND: [number, number] = [1007, 407];
export const STEPS: Steps = {
  r1: {t: 'Thử một câu lệnh ngắn', k: [{p: 0, shot: 'new', cam: [180, 160, 1100], cur: [900, 560]}, {p: 0.3, cam: [380, 335, 700], hide: true, shot: 'raw1', type: {l: [[466, 393, 330, 28]], d: 75}}, {e: 0.5, cur: SEND, click: 1}]},
  r1b: {t: 'Xem kết quả', k: [{p: 0, shot: 'raw3', cam: [330, 155, 860], hide: true}]},
  r2: {t: 'Xem kết quả', k: [{p: 0, cam: [370, 155, 740]}, {p: 0.36, box: [{r: [616, 160, 722, 185], c: C.red}, {r: [436, 199, 556, 224], c: C.red}, {r: [738, 238, 902, 263], c: C.red}], cur: [1000, 460]}, {p: 0.7, box: [{r: [616, 160, 722, 185], c: C.red}, {r: [436, 199, 556, 224], c: C.red, t: 'phải tự điền', side: 'right'}, {r: [738, 238, 902, 263], c: C.red}]}]},
  r3: {t: 'Xem kết quả', k: [{p: 0, box: [], cam: [370, 245, 740], cur: [1085, 560]}, {p: 0.25, box: [{r: [434, 473, 1062, 526], c: C.red, t: 'AI tự thêm', side: 'bottom'}]}]},
  r4: {t: 'Xem kết quả', k: [{p: 0.1, box: [], cam: [370, 155, 860]}]},
  a1: {t: 'Gõ phần Vai trò', k: [{p: 0, shot: 'new', cam: [180, 160, 1100], cur: [1000, 600]}, {p: 0.3, cur: [560, 407], click: 1, cam: box}, {p: 0.46, hide: true, shot: 'v1', type: {l: [[440, 390, 80, 26]], d: 30}}, {p: 0.66, box: [{r: [438, 390, 504, 415], c: C.purple, t: 'nhãn của phần này', side: 'right'}]}]},
  a2: {t: 'Gõ phần Vai trò', k: [{p: 0, box: []}, {p: 0.1, key: 'Shift + Enter'}, {p: 0.52, key: 'Enter = gửi ngay'}]},
  a3: {t: 'Gõ phần Vai trò', k: [{p: 0, key: null, shot: 'v2', type: {l: L(429, 500, 330), d: 130}}, {p: 1.02, box: [{r: [436, 389, 966, 466], c: C.purple}]}]},
  e1: {t: 'Gõ phần Bối cảnh', k: [{p: 0, shot: 'b1', cam: box, type: {l: L(500, 75, 516, 62), d: 150}}, {p: 0.98, box: [{r: [790, 513, 851, 537], c: C.orange}]}]},
  e2: {t: 'Gõ phần Bối cảnh', k: [{p: 0, box: [{r: [790, 513, 851, 537], c: C.orange, t: 'căn cứ để xét hạn đổi hàng', side: 'bottom'}]}]},
  e3: {t: 'Đặt tin nhắn của khách trong thẻ data', k: [{p: 0, box: [], shot: 'b2', type: {l: L(478, 52, 506, 434, 56), d: 115}}, {p: 1, box: [{r: [436, 466, 504, 490], c: C.red, t: 'mở thẻ', side: 'right'}, {r: [436, 539, 512, 563], c: C.red, t: 'đóng thẻ', side: 'right'}]}]},
  f1: {t: 'Gõ phần Nhiệm vụ', k: [{p: 0, shot: 't1', cam: box, type: {l: L(478, 80, 512, 508, 145), d: 190}}, {p: 1, box: [{r: [436, 466, 990, 566], c: C.pink}]}]},
  f2: {t: 'Gõ phần Nhiệm vụ', k: [{p: 0, box: [{r: [436, 466, 990, 566], c: C.pink, t: 'ba ý được đánh số'}]}]},
  i1: {t: 'Gõ phần Ràng buộc', k: [{p: 0, shot: 'k1', cam: box, type: {l: L(503, 90, 490, 326), d: 200}}, {p: 1, box: [{r: [436, 491, 980, 566], c: C.orange}]}]},
  i2: {t: 'Gõ phần Ràng buộc', k: [{p: 0, box: [{r: [654, 516, 716, 540], c: C.orange, t: '28 ngày vẫn nằm trong 60 ngày'}]}]},
  m1: {t: 'Gõ phần Định dạng đầu ra', k: [{p: 0, shot: 'o1', cam: box, type: {l: L(503, 132, 505, 184), d: 170}}, {p: 1, box: [{r: [436, 491, 990, 566], c: C.sky}]}]},
  m2: {t: 'Đọc lại toàn bộ prompt', k: [{p: 0, box: [], cur: [1130, 560]}, {p: 0.42, box: [{r: [998, 392, 1023, 417], c: C.red, t: 'mở rộng', side: 'left'}]}, {p: 0.6, cur: [1010, 404], click: 1}, {p: 0.68, shot: 'full', box: [], cam: [313, 80, 830]}, {p: 0.9, hide: true}]},
  m2b: {t: 'Đọc lại toàn bộ prompt', k: [{p: 0.26, box: [{r: [436, 99, 988, 176], c: C.purple, t: 'Vai trò', side: 'right'}]}, {p: 0.38, box: [{r: [436, 197, 988, 369], c: C.pink, t: 'Bối cảnh', side: 'right'}]}, {p: 0.5, cam: [313, 330, 830], box: [{r: [436, 392, 988, 491], c: C.sky, t: 'Nhiệm vụ', side: 'right'}]}, {p: 0.64, box: [{r: [436, 513, 988, 588], c: C.orange, t: 'Ràng buộc', side: 'right'}]}, {p: 0.82, box: [{r: [436, 611, 988, 685], c: G, t: 'Định dạng', side: 'right'}]}]},
  m3: {t: 'Gửi và xem kết quả', k: [{p: 0, box: [], cam: [313, 420, 830]}, {p: 0.62, key: 'Enter'}]},
  m4a: {t: 'Kiểm tra kết quả', k: [{p: 0, key: null, shot: 'res', cam: [180, 228, 890]}]},
  m4: {t: 'Kiểm tra kết quả', k: [{p: 0, box: [{r: [392, 241, 928, 266], c: G, t: '1. Mã đơn', side: 'left'}]}, {p: 0.45, box: [{r: [392, 317, 1060, 370], c: C.pink, t: '2. Lời xin lỗi', side: 'left'}]}]},
  m4b: {t: 'Kiểm tra kết quả', k: [{p: 0, box: [{r: [392, 380, 1060, 481], c: C.sky, t: '3. Hướng xử lý', side: 'left'}]}, {p: 0.3, box: [{r: [392, 380, 1060, 481], c: C.sky, t: '3. Hướng xử lý', side: 'left'}, {r: [641, 382, 828, 406], c: C.orange}]}]},
  m5: {t: 'Kiểm tra kết quả', k: [{p: 0, box: [{r: [392, 494, 1060, 544], c: G, t: '4. Câu hỏi', side: 'left'}]}]},
  m5b: {t: 'Kiểm tra kết quả', k: [{p: 0, box: []}, {p: 0.4, box: [{r: [392, 280, 1060, 620], c: G, t: '161 từ: đạt', side: 'left'}]}]},
  q1: {t: 'Bấm Chỉnh sửa', k: [{p: 0, shot: 'res', cam: [385, 55, 770], cur: [960, 380]}, {p: 0.2, cur: [880, 130]}, {p: 0.24, shot: 'hov'}, {p: 0.55, box: [{r: [1011, 195, 1037, 221], c: C.red, t: 'Chỉnh sửa', side: 'right'}]}, {p: 0.98, cur: [1024, 208], click: 1}]},
  q2: {t: 'Thêm yêu cầu vào Ràng buộc', k: [{p: 0, shot: 'ed1', cam: [560, 60, 620], box: [], hide: true}, {p: 0.12, box: [{r: [618, 164, 714, 188], c: C.orange, t: 'phần Ràng buộc', side: 'right'}]}, {p: 0.38, box: [], shot: 'ed2', type: {l: [[751, 237, 213, 25], [618, 262, 36, 24]], d: 75, bg: '#faf9f9'}}, {p: 0.95, box: [{r: [750, 237, 962, 260], c: C.orange, t: 'câu mới thêm', side: 'right'}, {r: [616, 262, 652, 285], c: C.orange}]}]},
  q3: {t: 'Cập nhật và xem kết quả', k: [{p: 0, box: [], cam: [560, 130, 620], cur: [1100, 330]}, {p: 0.85, cur: [1016, 384], click: 1}]},
  q4: {t: 'Cập nhật và xem kết quả', k: [{p: 0, shot: 'res2', cam: [190, 226, 910], hide: true}, {p: 0.3, box: [{r: [394, 278, 470, 302], c: G, t: 'đã đổi cách gọi', side: 'left'}, {r: [440, 281, 467, 300], c: C.yellow, nen: true}]}, {p: 0.62, box: [{r: [394, 278, 470, 302], c: G, t: 'đã đổi cách gọi', side: 'left'}, {r: [768, 240, 854, 264], c: C.sky}]}, {p: 0.76, box: [{r: [394, 278, 470, 302], c: G, t: 'đã đổi cách gọi', side: 'left'}, {r: [768, 240, 854, 264], c: C.sky}, {r: [394, 366, 626, 390], c: C.orange}]}]},
  s1: {t: 'Lỗi 1: bỏ trống phần Ràng buộc', k: [{p: 0, shot: 'new', cam: [180, 160, 1100], cur: [1000, 600]}]},
  s2: {t: 'Lỗi 1: bỏ trống phần Ràng buộc', k: [{p: 0, cam: box, hide: true, shot: 'm1', type: {l: L(403, 446, 528, 122), d: 140}}, {e: 0.5, cur: [1007, 503], click: 1}]},
  s2b: {t: 'Lỗi 1: bỏ trống phần Ràng buộc', k: [{p: 0, shot: 'm1r', cam: [330, 60, 800], hide: true}]},
  s3: {t: 'Lỗi 1: bỏ trống phần Ràng buộc', k: [{p: 0, cam: [370, 70, 740]}, {p: 0.3, box: [{r: [628, 280, 1054, 305], c: C.red, t: 'sai với chính sách 60 ngày'}]}]},
  s4: {t: 'Lỗi 1: bỏ trống phần Ràng buộc', k: [{p: 0, box: [{r: [596, 78, 1040, 154], c: C.purple, t: 'có vai trò, chưa có chính sách', side: 'left'}], cam: [330, 60, 780]}]},
  t1: {t: 'Lỗi 2: yêu cầu mơ hồ', k: [{p: 0, shot: 'm2', cam: box, type: {l: L(405, 520, 508), d: 130}}, {p: 0.8, box: [{r: [647, 417, 783, 442], c: C.red, t: 'mơ hồ', side: 'bottom'}], cur: [1100, 600]}, {e: 0.5, cur: [1007, 480], click: 1}]},
  t1b: {t: 'Lỗi 2: yêu cầu mơ hồ', k: [{p: 0, shot: 'm2r', cam: [370, 140, 740], box: [], hide: true}]},
  t2: {t: 'Lỗi 2: yêu cầu mơ hồ', k: [{p: 0.32, box: [{r: [434, 280, 808, 305], c: C.red, t: 'công ty không cho phép', side: 'right'}]}]},
  t3: {t: 'Lỗi 2: ghi lại cho rõ', k: [{p: 0, shot: 'm2e', cam: [385, 40, 770], box: [], type: {l: [[650, 114, 330, 25], [618, 139, 260, 24]], d: 130, bg: '#f7f8fa'}}, {p: 0.62, box: [{r: [648, 114, 978, 138], c: G}, {r: [616, 139, 712, 163], c: G}], cur: [1090, 300]}, {e: 0.5, cur: [1016, 189], click: 1, box: []}]},
  t3b: {t: 'Lỗi 2: ghi lại cho rõ', k: [{p: 0, shot: 'm2f', cam: [370, 140, 740], hide: true}]},
  t4: {t: 'Lỗi 2: ghi lại cho rõ', k: [{p: 0.5, box: [{r: [434, 342, 792, 367], c: C.orange, t: 'vẫn tự thêm', side: 'right'}]}]},
  t5: {t: 'Luôn đọc lại trước khi gửi', k: [{p: 0.2, box: [{r: [392, 236, 1060, 442], c: C.ink}]}]},
};
