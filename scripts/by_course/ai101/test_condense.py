import sys
import os
import re

SCRIPT_DIR = r"d:\Tài nguyên học tập\scripts\by_course\ai101"
sys.path.insert(0, SCRIPT_DIR)

from remediate_readings_s01_s04 import READINGS_S01_S04, ESSAYS_S01_S04

def get_plain_wc(s):
    no_code = re.sub(r"```.*?```", " ", s, flags=re.S)
    plain = re.sub(r"<[^>]+>", " ", no_code)
    return len(plain.split())

for k in sorted(READINGS_S01_S04.keys()):
    t = READINGS_S01_S04[k]
    fname = k.split("\\")[-1]
    print(f"{fname}: wc = {get_plain_wc(t)}")
