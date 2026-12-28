import json, sys

with open(r'd:\Tài nguyên học tập\scripts\by_course\da101\fb1_parsed.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

mode = sys.argv[1]
start = int(sys.argv[2])
end = int(sys.argv[3])

items = data[mode][start:end]
for i, item in enumerate(items, start=start+1):
    print(f"=== {mode.upper()} #{i}: {item.get('code', '')} ===")
    print(item.get('body', ''))
    print("\n" + "="*60 + "\n")
