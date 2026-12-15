#!/usr/bin/env python3
"""usage: python3 make_config.py OWNER REPO [BRANCH]"""
import json, os, sys
owner, repo = sys.argv[1], sys.argv[2]
branch = sys.argv[3] if len(sys.argv) > 3 else 'main'
site = 'https://%s.github.io/%s/' % (owner, repo)
api = site + 'asmrgay.json'
cfg = {
    'wallpaper': '',
    'sites': [
        {'key': 'asmrgay_novel', 'name': 'ASMRGay 有声小说', 'type': 1, 'api': api,
         'searchable': 0, 'quickSearch': 0, 'filterable': 0, 'ext': ''}
    ],
    'lives': [], 'parses': [], 'doh': [],
    'flags': ['youku', 'qq', 'iqiyi', 'letv', 'sohu', 'tudou', 'pptv', 'mgtv', 'wasu', 'bilibili'],
    'ijk': [], 'ads': [],
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tvbox.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(cfg, f, ensure_ascii=False, indent=1)
print('wrote', out, api)
