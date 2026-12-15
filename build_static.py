#!/usr/bin/env python3
"""Regenerate asmrgay.json (combined TVBox CMS v10 response) from asmrgay OpenList."""
import json, os, time, urllib.parse, urllib.request

BASE = 'https://www.asmrgay.com'
ROOT = '/asmr/中文音声/有声小说'
BOOKS = {1: '少妇白洁--叶倩彤', 2: '金麟岂是池中物--叶倩彤'}
NAMES = {1: '少妇白洁（叶倩彤演播）', 2: '金麟岂是池中物（叶倩彤演播）'}
UA = {'User-Agent': 'Mozilla/5.0', 'Content-Type': 'application/json'}

def post(path, body):
    req = urllib.request.Request(BASE + path, data=json.dumps(body).encode(), headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        j = json.loads(r.read().decode('utf-8', 'ignore'))
    if j.get('code') != 200:
        raise RuntimeError('asmrgay api error %s' % j.get('code'))
    return j['data']

def list_dir(path):
    names, page = [], 1
    while True:
        d = post('/api/fs/list', {'path': path, 'password': '', 'page': page, 'per_page': 100, 'refresh': False})
        names += [e['name'] for e in (d.get('content') or []) if not e.get('is_dir')]
        if page * 100 >= int(d.get('total') or 0):
            return names
        page += 1

def media_base(sample):
    d = post('/api/fs/get', {'path': sample, 'password': ''})
    u = urllib.parse.urlsplit(d['raw_url'])
    return u.scheme + '://' + u.netloc

def build():
    rows = []
    for bid, folder in BOOKS.items():
        folder_path = ROOT + '/' + folder
        names = list_dir(folder_path)
        audio = [n for n in names if n.lower().endswith(('.mp3', '.m4a', '.flac', '.wav', '.aac', '.ogg', '.opus'))]
        base = media_base(folder_path + '/' + audio[0])
        play = '#'.join('%s$%s' % (os.path.splitext(n)[0], base + urllib.parse.quote(folder_path + '/' + n, safe='/')) for n in audio)
        rows.append({
            'vod_id': str(bid), 'vod_name': NAMES[bid], 'vod_sub': '', 'vod_en': '', 'vod_pic': '',
            'vod_pic_thumb': '', 'vod_pic_slide': '', 'vod_actor': '叶倩彤', 'vod_director': '', 'vod_writer': '',
            'vod_douban_id': '', 'vod_douban_score': '', 'vod_score': '', 'vod_score_all': '', 'vod_score_num': '',
            'vod_lang': 'zh', 'vod_area': '', 'vod_year': '', 'vod_serial': '', 'vod_total': len(audio), 'vod_isend': '1',
            'vod_remarks': '%d集' % len(audio), 'vod_pubdate': '',
            'vod_content': 'ASMRGay 有声小说《%s》，叶倩彤演播，共 %d 集音频。' % (folder, len(audio)),
            'vod_blurb': '', 'vod_play_from': 'asmrgay', 'vod_play_server': 'no', 'vod_play_note': '',
            'vod_play_url': play, 'type_id': 1, 'type_name': '有声小说',
            'vod_time': time.strftime('%Y-%m-%d %H:%M:%S'),
        })
    doc = {'code': 1, 'msg': '数据列表', 'page': 1, 'pagecount': 1, 'limit': '20',
           'total': len(rows), 'list': rows, 'class': [{'type_id': 1, 'type_name': '有声小说'}]}
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'asmrgay.json')
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
    print('wrote', out, [(r['vod_name'], r['vod_total']) for r in rows])

if __name__ == '__main__':
    build()
