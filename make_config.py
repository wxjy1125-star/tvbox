#!/usr/bin/env python3
"""usage: python3 make_config.py OWNER REPO [BRANCH]"""
import json, os, sys
owner, repo = sys.argv[1], sys.argv[2]
site = 'https://%s.github.io/%s/' % (owner, repo)
sites = [
    {'key': 'asmrgay_baiJie', 'name': '少妇白洁（叶倩彤演播）', 'type': 1,
     'api': site + 'asmrgay_1.json', 'searchable': 0, 'quickSearch': 0, 'filterable': 0, 'ext': ''},
    {'key': 'asmrgay_jinLin', 'name': '金鳞岂是池中物（叶倩彤演播）', 'type': 1,
     'api': site + 'asmrgay_2.json', 'searchable': 0, 'quickSearch': 0, 'filterable': 0, 'ext': ''},
]
cfg = {
    'wallpaper': '', 'sites': sites, 'lives': [], 'parses': [], 'doh': [],
    'flags': ['youku', 'qq', 'iqiyi', 'letv', 'sohu', 'tudou', 'pptv', 'mgtv', 'wasu', 'bilibili'],
    'ijk': [], 'ads': [],
}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tvbox.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(cfg, f, ensure_ascii=False, indent=1)
print('wrote', out, [s['api'] for s in sites])
