import glob, os, sys

sys.stdout.reconfigure(encoding='utf-8')

base_dir = r"d:\Tài nguyên học tập\learning_material\output\pms\MAN101 - Quản trị học"
essays = glob.glob(os.path.join(base_dir, "**", "*Essay.md"), recursive=True)
essays = [f for f in essays if "_Archive" not in f]

print(f"Total Essay files: {len(essays)}")
for e in sorted(essays):
    rel = os.path.relpath(e, base_dir)
    sz = os.path.getsize(e)
    print(f"{rel} ({sz} bytes)")
