#!/usr/bin/env python3
"""Fetch Collect-IPTV's M3U playlist and convert it to DIYP-style TXT."""
import collections
import pathlib
import re
import urllib.request

SRC = "https://raw.githubusercontent.com/zilong7728/Collect-IPTV/refs/heads/main/best_sorted.m3u"
OUT = pathlib.Path("collect_iptv.txt")


def main():
    req = urllib.request.Request(SRC, headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=90).read().decode("utf-8", "replace")

    groups = collections.OrderedDict()
    pending = None
    for raw in data.splitlines():
        line = raw.strip()
        if line.startswith("#EXTINF"):
            m = re.search(r'group-title="([^"]*)"', line)
            group = m.group(1).strip() if m and m.group(1).strip() else "其他"
            name = line.rsplit(",", 1)[-1].strip() if "," in line else ""
            pending = (group, name)
        elif line and not line.startswith("#"):
            if pending and pending[1]:
                groups.setdefault(pending[0], []).append((pending[1], line))
            pending = None

    out = []
    for group, items in groups.items():
        out.append(group + ",#genre#")
        for name, url in items:
            out.append(name.replace(",", " ") + "," + url)
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print("entries", sum(len(v) for v in groups.values()), "groups", len(groups))


if __name__ == "__main__":
    main()
