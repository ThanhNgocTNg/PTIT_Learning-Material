with open('cli/curriculum_parser.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()
in_func = False
with open('temp_func.txt', 'w', encoding='utf-8') as fw:
    for line in lines:
        if line.startswith('def parse_all_sessions'):
            in_func = True
        if in_func:
            fw.write(line)
            if line.startswith('def ') and not line.startswith('def parse_all_sessions'):
                break
