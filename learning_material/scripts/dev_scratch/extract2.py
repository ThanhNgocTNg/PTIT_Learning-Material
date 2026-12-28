with open('cli/curriculum_parser.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()
in_func = False
with open('extract_init.txt', 'w', encoding='utf-8') as fw:
    for line in lines:
        if line.startswith('def initialize_skeleton_structure'):
            in_func = True
        if in_func:
            fw.write(line)
            if line.startswith('def ') and not line.startswith('def initialize_skeleton_structure'):
                break
