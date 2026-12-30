import glob, re, sys
from pathlib import Path as _Path

REPO_ROOT = _Path(__file__).resolve().parents[2]

sys.stdout.reconfigure(encoding='utf-8')

urls = set()
for ext in ['*.md', '*.json', '*.py', '*.txt']:
    for f in glob.glob(f'{REPO_ROOT.as_posix()}/**/{ext}', recursive=True):
        try:
            with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
                for line in fp:
                    for m in re.findall(r'https?://[^\s"\'\)\>]+', line):
                        if 'rikkei' in m.lower():
                            urls.add(m)
        except:
            pass

for u in sorted(urls):
    print(u)
