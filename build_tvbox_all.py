#!/usr/bin/env python3
"""Build static TVBox CMS JSON chunks for ALL audio files on asmrgay.com.

Reads the crawled directory cache (asmrgay_tree.json), groups audio files by
top-level section, and writes one single-work TVBox CMS JSON per chunk plus a
TVBox config tvbox.json.
"""
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

CACHE = '/root/workspace/asmrgay_tree.json'
OUT = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://www.asmrgay.com'
MEDIA_BASE_DEFAULT = 'https://asmr.121231234.xyz'
ROOTS = ['/asmr', '/asmr2', '/asmr4', '/asmr6']
ROOT_LABEL = {'/asmr2': '同人音声', '/asmr4': '录播', '/asmr6': '音声视频'}
AUDIO = ('.mp3', '.m4a', '.flac', '.wav', '.aac', '.ogg', '.opus')
SKIP_PREFIXES = ('/asmr/中文音声/有声小说',)
CHUNK = 500  # episodes per TVBox site
OWNER_REPO = sys.argv[1] if len(sys.argv) > 1 else 'wxjy1125-star/tvbox'


def natural_key(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', s)]


def discover_media_base(sample_path):
    try:
        req = urllib.request.Request(BASE + '/api/fs/get',
                                     data=json.dumps({'path': sample_path, 'password': ''}).encode(),
                                     headers={'Content-Type': 'application/json', 'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as r:
            j = json.loads(r.read().decode('utf-8', 'ignore'))
        u = urllib.parse.urlsplit(j['data']['raw_url'])
        if u.scheme == 'https' and u.netloc:
            return u.scheme + '://' + u.netloc
    except Exception as e:
        print('media base discovery failed:', e)
    return MEDIA_BASE_DEFAULT


def clean_label(s):
    s = re.sub(r'[#$]', ' ', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:200]


def main():
    cache = json.load(open(CACHE))
    # collect audio files recursively
    by_group = {}  # group name -> [(rel_to_group, full_path, size)]
    missing = 0
    for root in ROOTS:
        def walk(path):
            nonlocal missing
            if any(path == p or path.startswith(p + '/') for p in SKIP_PREFIXES):
                return
            rec = cache.get(path)
            if not rec:
                missing += 1
                return
            for it in rec['entries']:
                child = path.rstrip('/') + '/' + it['name']
                if it['is_dir']:
                    walk(child)
                elif it['name'].lower().endswith(AUDIO):
                    rel = path[len(root):].strip('/')
                    parts = rel.split('/') if rel else []
                    # group: for /asmr by second-level dir; else by root label
                    if root == '/asmr':
                        group = (parts[0] if parts else '未分类')
                        rel_label = '/'.join(parts[1:] + [it['name']]) if len(parts) > 1 else it['name']
                    else:
                        group = ROOT_LABEL.get(root, root.strip('/'))
                        rel_label = '/'.join(parts + [it['name']]) if parts else it['name']
                    by_group.setdefault(group, []).append((rel_label, child, it['size']))
        walk(root)
    if missing:
        print('WARNING: %d directories missing from crawl cache' % missing)
    total_audio = sum(len(v) for v in by_group.values())
    total_size = sum(f[2] for v in by_group.values() for f in v)
    print('audio files', total_audio, 'total GB %.1f' % (total_size / 1e9), 'groups', len(by_group))
    if total_audio == 0:
        raise SystemExit('no audio files found')
    sample = next(iter(by_group.values()))[0][1]
    media_base = discover_media_base(sample)
    print('media base', media_base)

    site_root = 'https://%s.github.io/%s/' % tuple(OWNER_REPO.split('/', 1)) if '/' in OWNER_REPO else ''
    sites = [
        {'key': 'asmrgay_baiJie', 'name': '少妇白洁（叶倩彤演播）', 'type': 1,
         'api': site_root + 'asmrgay_1.json', 'searchable': 0, 'quickSearch': 0, 'filterable': 0, 'ext': ''},
        {'key': 'asmrgay_jinLin', 'name': '金鳞岂是池中物（叶倩彤演播）', 'type': 1,
         'api': site_root + 'asmrgay_2.json', 'searchable': 0, 'quickSearch': 0, 'filterable': 0, 'ext': ''},
    ]
    chunks_meta = []
    idx = 0
    for group in sorted(by_group, key=natural_key):
        files = sorted(by_group[group], key=lambda x: natural_key(x[0]))
        nchunks = (len(files) + CHUNK - 1) // CHUNK
        for ci in range(nchunks):
            part = files[ci * CHUNK:(ci + 1) * CHUNK]
            idx += 1
            name = group if nchunks == 1 else '%s %02d' % (group, ci + 1)
            label = name if nchunks == 1 else '%s (%d/%d)' % (group, ci + 1, nchunks)
            episodes = []
            for rel_label, full_path, size in part:
                url = media_base + urllib.parse.quote(full_path, safe='/')
                episodes.append('%s$%s' % (clean_label(rel_label), url))
            play_url = '#'.join(episodes)
            vod = {
                'vod_id': str(idx), 'vod_name': label, 'vod_sub': '', 'vod_en': '', 'vod_pic': '',
                'vod_pic_thumb': '', 'vod_pic_slide': '', 'vod_actor': '', 'vod_director': '', 'vod_writer': '',
                'vod_douban_id': '', 'vod_douban_score': '', 'vod_score': '', 'vod_score_all': '', 'vod_score_num': '',
                'vod_lang': 'zh', 'vod_area': '', 'vod_year': '', 'vod_serial': '', 'vod_total': len(part),
                'vod_isend': '1', 'vod_remarks': '%d集' % len(part), 'vod_pubdate': '',
                'vod_content': 'ASMRGay %s，共 %d 个音频文件（第 %d/%d 部分）。' % (group, len(files), ci + 1, nchunks),
                'vod_blurb': '', 'vod_play_from': 'asmrgay', 'vod_play_server': 'no', 'vod_play_note': '',
                'vod_play_url': play_url, 'type_id': 1, 'type_name': group,
                'vod_time': time.strftime('%Y-%m-%d %H:%M:%S'),
            }
            doc = {'code': 1, 'msg': '数据列表', 'page': 1, 'pagecount': 1, 'limit': '20',
                   'total': 1, 'list': [vod], 'class': [{'type_id': 1, 'type_name': group}]}
            fname = 'asmrgay_all_%03d.json' % idx
            with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
                json.dump(doc, f, ensure_ascii=False, separators=(',', ':'))
            site_url = site_root
            sites.append({'key': 'asmrgay_%03d' % idx, 'name': label, 'type': 1,
                          'api': site_url + fname, 'searchable': 0, 'quickSearch': 0,
                          'filterable': 0, 'ext': ''})
            chunks_meta.append({'file': fname, 'site': label, 'episodes': len(part)})
    cfg = {'wallpaper': '', 'sites': sites, 'lives': [], 'parses': [], 'doh': [],
           'flags': ['youku', 'qq', 'iqiyi', 'letv', 'sohu', 'tudou', 'pptv', 'mgtv', 'wasu', 'bilibili'],
           'ijk': [], 'ads': []}
    with open(os.path.join(OUT, 'tvbox.json'), 'w', encoding='utf-8') as f:
        json.dump(cfg, f, ensure_ascii=False, separators=(',', ':'))
    with open(os.path.join(OUT, 'chunks.json'), 'w', encoding='utf-8') as f:
        json.dump(chunks_meta, f, ensure_ascii=False, indent=1)
    print('sites', len(sites), 'audio files', total_audio)
    print('groups:', {g: len(v) for g, v in sorted(by_group.items(), key=lambda x: natural_key(x[0]))})


if __name__ == '__main__':
    main()
