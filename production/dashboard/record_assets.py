#!/usr/bin/env python3
"""Read an Artifact asset-upload result on stdin and record job_id -> /_blob url in state.json media."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
p = os.path.join(HERE, "state.json")
s = json.load(open(p))
n = 0
for m in re.finditer(r'media/([0-9a-f-]{36})\.mp4"[^\n]*?"(/_blob/[0-9a-f]{32})"', sys.stdin.read()):
    s.setdefault("media", {})[m.group(1)] = m.group(2); n += 1
json.dump(s, open(p, "w"), indent=1, ensure_ascii=False)
print("recorded", n)
