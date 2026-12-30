export type Box = {r: [number, number, number, number]; c?: string; t?: string; side?: 'top' | 'right' | 'bottom' | 'left'; /** tô nền như bút dạ quang thay vì vẽ khung, dùng cho đúng từ đang nói tới */ nen?: boolean};
/** [chữ, màu, ý nghĩa bằng tiếng Việt] cho công thức hoặc câu lệnh hiện ở đáy khung demo */
export type Tok = [string, string, string?];
/** Một mốc thao tác. p = vị trí trong câu đọc (0 đầu câu, 1 cuối câu). */
/** Hoặc e = số giây tính ngược từ cuối câu (kể cả khoảng nghỉ), dùng cho cú bấm gửi sau khi người xem đọc xong. */
export type K = {p?: number; e?: number; shot?: string; type?: {l: [number, number, number, number][]; d: number; bg?: string}; cam?: [number, number, number]; cur?: [number, number]; click?: 1 | 2; box?: Box[]; fx?: Tok[] | null; n?: number; key?: string | null; hide?: boolean};
export type Steps = Record<string, {t: string; k: K[]}>;
