import os
# -*- coding: utf-8 -*-
import urllib.request
import json
import ssl

TOKEN = os.environ.get("LMS_TOKEN", "")
STAFF_API = "https://lmsapi.rikkeiedu.com/v1/staff"

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

req = urllib.request.Request(
    f"{STAFF_API}/quizzes?search=DA301&limit=200",
    headers={"Authorization": f"Bearer {TOKEN}", "User-Agent": "Mozilla/5.0"}
)
try:
    with urllib.request.urlopen(req, context=ctx) as resp:
        data = json.loads(resp.read().decode('utf-8'))
        items = data.get('data', {}).get('items', [])
        print(f"Total quizzes found on LMS with search=DA301: {len(items)}")
        for it in items:
            q_len = len(it.get('questions', []))
            print(f"ID: {it.get('id')} | Title: {it.get('title')} | Qs: {q_len}")
except Exception as e:
    print("Error:", e)
