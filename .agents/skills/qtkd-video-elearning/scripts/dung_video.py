#!/usr/bin/env python3
"""Dựng video bài học. Chạy từ bất kỳ đâu:  python dung_video.py <lệnh> <thư mục bài>

  kiem-tra   soát lời giảng: từ cấm, câu quá dài, câu mở/kết, tên bài khớp bài đọc, cảnh demo sau lý thuyết
  giong      tạo giọng Hải Đăng (chỉ đọc lại câu đã đổi) -> _lam/voice, lines.json
  nghe       cho máy nghe lại mọi câu có tên riêng, thuật ngữ -> _lam/nghe_lai.md (câu sai: đổi phiên âm hoặc đọc lại bằng: giong <bài> <mã câu>)
  chuan-bi   gom tài nguyên, phóng ảnh demo 2x, cài Remotion lần đầu, kiểm tra kiểu TypeScript
  anh        chụp thử:  anh <bài> h1:0.5 r2:0.9 ...   (không ghi gì thêm = giữa và cuối mọi câu) -> _lam/kiem_tra
  dung       dựng phần bài học -> _lam/bai.mp4 (chia đoạn, chạy lại thì chỉ dựng đoạn còn thiếu)
  ghep       intro + bài + nhạc nền nhẹ + outro -> _lam/<tên thư mục>.mp4

Biến môi trường: CHROME = đường dẫn Chrome/headless shell (nếu Remotion không tự tải được).
"""
import hashlib, importlib.util, json, os, re, shutil, subprocess, sys, unicodedata
from pathlib import Path
SKILL = Path(__file__).resolve().parent.parent; ENG = SKILL / 'engine'; TS = SKILL / 'assets'
IO = -19  # intro, outro: chỗ to nhất nhỏ hơn giọng giảng (-16 LUFS) khoảng 3 LU, vì nhạc dày nghe to hơn lời nói cùng mức
FPS, DOAN = 30, 3600  # mỗi đoạn dựng 2 phút
TOC_DO = 0.946  # tốc độ đọc đã được duyệt. Video bị chê nhanh thì tăng khoảng nghỉ trong script.py, không giảm số này

def ff():
    if shutil.which('ffmpeg'): return shutil.which('ffmpeg')
    import imageio_ffmpeg; return imageio_ffmpeg.get_ffmpeg_exe()
def run(c, **k): print('>', ' '.join(map(str, c))[:150], flush=True); subprocess.run(list(map(str, c)), check=True, **k)
def loi_giang(b):
    s = importlib.util.spec_from_file_location('script', b / 'script.py'); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.L

# phiên âm: từ điển chung của skill, bài nào có tên riêng thì thêm phien-am.json trong thư mục bài
def phien_am(b):
    d = json.loads((SKILL / 'references/phien-am.json').read_text('utf-8')); f = b / 'phien-am.json'
    if f.exists(): d.update(json.loads(f.read_text('utf-8')))
    return {k: v for k, v in d.items() if not k.startswith('_')}
def mau_tu(d): return re.compile(r'(?<!\w)(' + '|'.join(re.escape(k) for k in sorted(d, key=len, reverse=True)) + r')(?!\w)', re.I)
def tim_tu(d, t):
    """các mục trong từ điển có mặt trong câu t"""
    k = {x.lower(): x for x in d}; return list(dict.fromkeys(k[m.lower()] for m in mau_tu(d).findall(t)))
def loi_doc(d, t):
    k = {x.lower(): v for x, v in d.items()}; return mau_tu(d).sub(lambda m: k[m[0].lower()].get('doc') or m[0], t)
AM_TIET = re.compile(r'^(ngh|ng|gh|gi|kh|nh|ph|th|tr|ch|qu|[bcdghklmnpqrstvx])?[aeiouy]{1,3}(ng|nh|ch|[cmnpt])?$')
def tu_la(t):
    """từ không phải âm tiết tiếng Việt: máy đọc dễ sai"""
    bo = lambda w: ''.join(c for c in unicodedata.normalize('NFD', w.lower().replace('đ', 'd')) if not unicodedata.combining(c))
    return [w for w in re.findall(r'[^\W\d_]+', t) if not AM_TIET.match(bo(w))]
def bai(b): return json.loads((b / 'bai.json').read_text('utf-8'))

CAM = {  # lời nói suồng sã, dịch máy hoặc ẩn dụ gượng -> cách nói chuẩn
 'mang về': 'cần ghi nhớ', 'bẫy': 'lỗi thường gặp', 'chặng': 'phần', 'cái mã': 'mã sản phẩm', 'làm thật': 'thực hành', 'mảnh': 'phần',
 'ghế': 'vị trí, ký tự', 'cái kéo': 'gọi đúng tên tính năng', 'tấm gương': 'gọi đúng tên hàm', 'keo dán': 'dấu &', 'chốt sổ': 'dữ liệu đã cố định',
 'nhé': 'bỏ', 'hãy cùng': 'bỏ', 'khám phá': 'tìm hiểu', 'tuyệt vời': 'bỏ', 'thú vị là': 'bỏ', 'các em': 'các bạn', 'chúng ta': 'mình, các bạn'}
MO, KET = 'Chào mừng các bạn quay trở lại với Rikkei Education.', 'Cảm ơn các bạn đã theo dõi, hẹn gặp lại trong các bài học tiếp theo.'

def kiem_tra(b, *_):
    L, B, loi, luu = loi_giang(b), bai(b), [], []; PA, la = phien_am(b), {}; ids = [x[1] for x in L]
    if len(set(ids)) != len(ids): loi.append('mã câu bị trùng')
    if L[0][2] != MO: loi.append('câu mở đầu phải là: ' + MO)
    if L[-1][2] != KET: loi.append('câu kết phải là: ' + KET)
    noi = []
    for sc, i, cap, sp, pa in L:
        for k, v in CAM.items():
            if re.search(rf'(?<!\w){k}(?!\w)', cap, re.I): loi.append(f'{i}: có "{k}" -> {v}')
        if len(cap.split()) > 36: luu.append(f'{i}: câu {len(cap.split())} tiếng, nên tách')
        if re.search(r'\d', sp or cap): luu.append(f'{i}: còn chữ số trong lời đọc, nên viết bằng chữ')
        for w in tu_la(mau_tu(PA).sub(' ', sp or cap)): la.setdefault(w, []).append(i)
        for k in re.findall(r'tuy vậy|vì vậy|vì thế|do đó|tuy nhiên|nhưng', cap, re.I):
            if k.lower() == 'tuy vậy': loi.append(f'{i}: "tuy vậy" dễ nghe nhầm thành "vì vậy" -> tuy nhiên, nhưng')
            else: noi.append(f'{i} ({k.lower()})')
        if '—' in cap or '–' in cap: loi.append(f'{i}: có gạch ngang dài')
    buoc = (b / 'buoc.tsx').read_text('utf-8') if (b / 'buoc.tsx').exists() else ''
    canh = list(dict.fromkeys(x[0] for x in L)); demo = {s for s in canh if all(re.search(rf'^\s*{x[1]}: \{{', buoc, re.M) for x in L if x[0] == s)}
    print('Thứ tự:', ' > '.join(('[DEMO] ' if s in demo else '') + s for s in canh))
    ly = 0
    for s in canh:
        if s in demo: ly = 0
        elif s not in ('bia', 'nho', 'luyen', 'ket') and not any(p['canh'] == s for p in B['phan']): ly += 1
        if ly > 2: luu.append(f'cảnh {s}: đã 3 cảnh lý thuyết liền nhau chưa có demo')
    for sc, i, cap, sp, pa in L:
        r = re.search(rf'^\s*{i}: \{{.*$', buoc, re.M); r = r[0] if r else ''
        if 'type: {' in r and 'l: [[' not in r and pa < 1.8: luu.append(f'{i}: gõ đoạn dài mà chỉ nghỉ {pa}s, nên từ 1,8s để người xem đọc')
    for w, i in la.items(): loi.append(f'"{w}" ({", ".join(i)}) chưa có trong phien-am.json: thử cách đọc rồi thêm vào')
    if noi: print('Đọc lại từ nối, hai vế có đúng quan hệ không:', ', '.join(noi))
    if any(x[0] == 'luyen' for x in L):
        if [x for x in L if x[0] == 'luyen'][-1][4] < 6: loi.append('cảnh luyen: câu cuối phải nghỉ từ 6s để người xem đọc hết đề bài')
    gh = [x[1] for x in L if re.search(r'(tối đa|từ|dưới) \d+[^.]{0,12} từ\b', x[2])]
    if gh and not any(re.search(r'(có|được|còn) \d+ từ', x[2]) for x in L): loi.append(f'prompt có giới hạn số từ ({", ".join(gh)}) nhưng không câu nào nêu số từ đếm được của kết quả')
    root = next((p for p in SKILL.parents if (p / 'learning_material').is_dir()), None); src = root / B['nguon'] if root else None
    if src and src.exists():
        t = (str(src) + src.read_text('utf-8')[:3000]).lower()
        for k in ('lesson_ten', 'session_ten'):
            if B[k].lower() not in t: loi.append(f'{k} "{B[k]}" không khớp đầu bài đọc')
    else: luu.append('không thấy bài đọc nguồn để đối chiếu tên Session/Lesson')
    for x in luu: print('Lưu ý:', x)
    for x in loi: print('LỖI:', x)
    print('Đạt' if not loi else f'{len(loi)} lỗi'); sys.exit(1 if loi else 0)

def giong(b, *only):
    import numpy as np, soundfile as sf
    v = b / '_lam/voice'; v.mkdir(parents=True, exist_ok=True); tts, out, PA = None, [], phien_am(b); os.environ.setdefault('HF_HUB_DISABLE_XET', '1')
    for sc, i, cap, sp, pa in loi_giang(b):
        sp = loi_doc(PA, sp or cap); h = hashlib.md5(sp.encode()).hexdigest()[:8]; w, m, g = v / f'{i}.wav', v / f'{i}.txt', v / f'{i}_goc.wav'
        cu = m.read_text().split() if m.exists() else []
        if i in only or not (cu[:1] == [h] and (cu == [h, str(TOC_DO)] and w.exists() or g.exists())):
            if tts is None:
                from vieneu import Vieneu; tts = Vieneu()
            a = np.asarray(tts.infer(sp, voice='Hải Đăng'), dtype=np.float32).reshape(-1); sr = tts.sample_rate
            n = int(.02 * sr); r = np.array([np.abs(a[k:k + n]).max() for k in range(0, len(a), n)]); ix = np.where(r > .012)[0]  # cắt lặng hai đầu
            sf.write(g, a[max(0, ix[0] * n - int(.03 * sr)):min(len(a), (ix[-1] + 1) * n + int(.08 * sr))], sr)
            cu = []; print(i, end=' ', flush=True)
        if cu != [h, str(TOC_DO)] or not w.exists():
            subprocess.run([ff(), '-y', '-loglevel', 'error', '-i', g, '-af', f'atempo={TOC_DO},loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', '48000', '-ac', '1', w], check=True)
            m.write_text(f'{h} {TOC_DO}')
        x, sr = sf.read(w); out.append(dict(scene=sc, id=i, cap=cap, sp=sp, dur=round(len(x) / sr, 3), pause=pa))
    (b / 'lines.json').write_text(json.dumps(out, ensure_ascii=False, indent=0), 'utf-8')
    d = sum(o['dur'] for o in out); t = d + sum(o['pause'] for o in out); n = sum(len(o['sp'].replace('-', ' ').split()) for o in out)
    print(f'\n{len(out)} câu, {t / 60:.1f} phút, {n / d * 60:.0f} tiếng/phút')

def nghe(b, *only):
    """Nhận dạng lại giọng vừa tạo. Máy nghe chỉ để khoanh vùng, người làm vẫn phải nghe các mốc trong bảng."""
    import numpy as np, soundfile as sf
    from faster_whisper import WhisperModel
    PA, G = phien_am(b), {x[1]: x for x in loi_giang(b)}; L = json.loads((b / 'lines.json').read_text('utf-8')); (b / '_lam').mkdir(exist_ok=True)
    nho = b / '_lam/nghe.json'; cu = json.loads(nho.read_text('utf-8')) if nho.exists() else {}; m, t, sai, hang = None, do_dai(TS / 'intro.mp4'), 0, []
    for l in L:
        i, bd = l['id'], t; t += l['dur'] + l['pause']
        if i not in G or only and i not in only: continue
        ks = tim_tu(PA, (G[i][3] or G[i][2]) + ' ' + G[i][2])
        if not ks: continue
        w = b / f'_lam/voice/{i}.wav'; h = hashlib.md5(w.read_bytes()).hexdigest()[:10]
        if cu.get(i, [''])[0] != h:
            m = m or WhisperModel('large-v3-turbo', device='cpu', compute_type='int8'); a, sr = sf.read(w, dtype='float32'); n = int(len(a) * 16000 / sr)
            a = np.interp(np.arange(n) * sr / 16000, np.arange(len(a)), a).astype('float32')
            cu[i] = [h, ' '.join(s.text.strip() for s in m.transcribe(a, language='vi', beam_size=3)[0])]; nho.write_text(json.dumps(cu, ensure_ascii=False, indent=0), 'utf-8')
        x = cu[i][1]; hong = [k for k in ks if not re.search(PA[k].get('nghe') or re.escape(k), x, re.I)]; sai += bool(hong)
        moc = f'{int(bd // 60)}:{int(bd % 60):02d}'; hang.append(f"| {'**NGHI SAI**' if hong else 'ổn'} | {moc} | {i} | {', '.join(hong or ks)} | {x} |")
        if hong: print(f'NGHI SAI {moc} {i}: {", ".join(hong)} | nghe được: {x}', flush=True)
    (b / '_lam/nghe_lai.md').write_text('| Kết quả | Mốc trong video | Câu | Từ cần nghe | Máy nghe được |\n|---|---|---|---|---|\n' + '\n'.join(hang) + '\n', 'utf-8')
    print(f'{len(hang)} câu có tên riêng, thuật ngữ; {sai} câu nghi sai. Nghe lại theo mốc trong', b / '_lam/nghe_lai.md'); sys.exit(1 if sai else 0)

def do_dai(f):
    x = re.search(r'Duration: (\d+):(\d+):([\d.]+)', subprocess.run([ff(), '-hide_banner', '-i', str(f)], capture_output=True, text=True).stderr); return int(x[1]) * 3600 + int(x[2]) * 60 + float(x[3])

def chuan_bi(b, *_):
    pub = b / '_lam/public'; (pub / 's').mkdir(parents=True, exist_ok=True)
    for f in [*TS.glob('*.png'), TS / 'click.wav', *(TS / 'fonts').glob('*.woff2')]: shutil.copy(f, pub / f.name)
    shutil.copytree(b / '_lam/voice', pub / 'v', dirs_exist_ok=True, ignore=shutil.ignore_patterns('*_goc.wav', '*.txt'))
    from PIL import Image, ImageFilter
    for f in (b / 'anh').glob('*.png'):
        o = pub / 's' / f.name
        if not o.exists() or o.stat().st_mtime < f.stat().st_mtime:
            im = Image.open(f).convert('RGB'); im.resize((im.width * 2, im.height * 2), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1, 50, 0)).save(o)
    les = ENG / 'src/lesson'; shutil.rmtree(les, ignore_errors=True); les.mkdir(parents=True)
    for n in ('bai.json', 'lines.json', 'buoc.tsx', 'canh.tsx'): shutil.copy(b / n, les / n)
    if not (ENG / 'node_modules').exists(): run(['npm', 'install', '--no-audit', '--no-fund'], cwd=ENG)
    run(['npx', 'tsc', '-p', '.'], cwd=ENG); return pub

def anh(b, *ids):
    pub = chuan_bi(b)
    if not ids: ids = [f"{l['id']}:{p}" for l in json.loads((b / 'lines.json').read_text('utf-8')) for p in ('0.5', '1')]
    run(['node', ENG / 'stills.mjs', pub, b / '_lam/kiem_tra', *ids], cwd=ENG)

def dung(b, *_):
    pub = chuan_bi(b); L = json.loads((b / 'lines.json').read_text('utf-8')); n = sum(round((l['dur'] + l['pause']) * FPS) for l in L)
    d = b / '_lam/doan'; d.mkdir(exist_ok=True); h = hashlib.md5(b''.join(p.read_bytes() for p in sorted([*(ENG / 'src').rglob('*.ts*'), *(ENG / 'src').rglob('*.json'), *(pub / 's').glob('*.png')]))).hexdigest()[:8]; ds = []
    for k, a in enumerate(range(0, n, DOAN)):
        o = d / f'{h}_{k}.mp4'; ds.append(o)
        if o.exists(): continue
        t = d / f'_tam_{k}.mp4'; br = [f"--browser-executable={os.environ['CHROME']}"] if os.environ.get('CHROME') else []
        run(['npx', 'remotion', 'render', 'src/index.tsx', 'Lesson', t, f'--public-dir={pub}', f'--frames={a}-{min(n, a + DOAN) - 1}', '--crf=16', '--muted', f'--concurrency={os.cpu_count()}', '--log=error', *br], cwd=ENG); t.rename(o)

    ls = d / 'ds.txt'; ls.write_text(''.join(f"file '{o}'\n" for o in ds))
    # tiếng dựng liền một mạch cho cả bài, nếu không câu đọc sẽ hở ở chỗ nối đoạn
    hv = hashlib.md5(b''.join(p.read_bytes() for p in sorted((pub / 'v').glob('*.wav')))).hexdigest()[:8]; w = d / f'{h}_{hv}.wav'; br = [f"--browser-executable={os.environ['CHROME']}"] if os.environ.get('CHROME') else []
    if not w.exists(): run(['npx', 'remotion', 'render', 'src/index.tsx', 'Lesson', w, f'--public-dir={pub}', '--codec=wav', f'--concurrency={os.cpu_count()}', '--log=error', *br], cwd=ENG)
    run([ff(), '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', ls, '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', b / '_lam/bai.mp4']); print(b / '_lam/bai.mp4', f'{n / FPS / 60:.1f} phút')

def do_to(f):
    """độ to lớn nhất trong 3 giây liên tiếp (LUFS)"""
    t = subprocess.run([ff(), '-hide_banner', '-nostats', '-i', str(f), '-vn', '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return max(float(x) for x in re.findall(r' S:\s*(-?[\d.]+)', t))

def ghep(b, *a):
    ra = b / f'_lam/{b.resolve().name}.mp4'; db = float(a[0]) if a else -15; f = ff()
    d = sum(round((l['dur'] + l['pause']) * FPS) for l in json.loads((b / 'lines.json').read_text('utf-8'))) / FPS
    V = 'scale=1920:1080,fps=30,setsar=1,format=yuv420p'; A = 'aresample=48000,aformat=channel_layouts=stereo'; N = 'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000'
    g = (f'[0:v]{V}[v0];[1:v]{V}[v1];[2:v]{V}[v2];[0:a]{A},volume={IO - do_to(TS / 'intro.mp4'):.1f}dB[a0];[2:a]{A},volume={IO - do_to(TS / 'outro.mp4'):.1f}dB[a2];[1:a]{A},apad,atrim=0:{d:.3f},asplit[g][k];'
         f'[3:a]{A},atrim=0:{d:.3f},volume={db}dB,afade=t=in:d=2.5,afade=t=out:st={d - 3.5:.2f}:d=3.5[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=60:release=900[n];'
         f'[g][n]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.89[a1];[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]')
    run([f, '-y', '-loglevel', 'error', '-i', TS / 'intro.mp4', '-i', b / '_lam/bai.mp4', '-i', TS / 'outro.mp4', '-stream_loop', '-1', '-i', TS / 'nhac_nen.mp3', '-filter_complex', g,
         '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', ra]); print(ra)

if __name__ == '__main__':
    lenh = {'kiem-tra': kiem_tra, 'giong': giong, 'nghe': nghe, 'chuan-bi': chuan_bi, 'anh': anh, 'dung': dung, 'ghep': ghep}
    if len(sys.argv) < 3 or sys.argv[1] not in lenh: sys.exit(__doc__)
    lenh[sys.argv[1]](Path(sys.argv[2]).resolve(), *sys.argv[3:])
