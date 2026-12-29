export type Box = {r: [number, number, number, number]; c?: string; t?: string; side?: 'top' | 'right' | 'bottom' | 'left'};
/** [chữ, màu, ý nghĩa bằng tiếng Việt] cho công thức hoặc câu lệnh hiện ở đáy khung demo */
export type Tok = [string, string, string?];
/** Một mốc thao tác. p = vị trí trong câu đọc (0 đầu câu, 1 cuối câu). */
export type K = {p: number; shot?: string; type?: {l: [number, number, number, number][]; d: number; bg?: string}; cam?: [number, number, number]; cur?: [number, number]; click?: 1 | 2; box?: Box[]; fx?: Tok[] | null; n?: number; key?: string | null; hide?: boolean};
export type Steps = Record<string, {t: string; k: K[]}>;
