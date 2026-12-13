#!/usr/bin/env python3
"""Merge a saved show_generations JSON reply into state.json's live-studio snapshot.

Usage: python3 snapshot.py <show_generations.json>
Prints a summary and the completed videos whose small mp4 (media/<id>.mp4) still needs uploading
as an artifact asset (then record "/_blob/<id>" under state["media"][job_id]).
"""
import json, os, sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
state_p = os.path.join(HERE, "state.json")
s = json.load(open(state_p))
t0 = datetime.fromisoformat(s["production_start"].replace("Z", "+00:00")).timestamp()
reply = json.load(open(sys.argv[1]))
gens = {g["id"]: g for g in s.get("generations", [])}
for g in reply.get("items", []):
    if g.get("createdAt", 0) < t0:
        continue
    r, p = g.get("results") or {}, g.get("params") or {}
    pr = p.get("prompt") if isinstance(p.get("prompt"), str) else ""
    pr = " ".join(pr.replace("No subtitles. No on-screen text. No captions. No music.", "").split())
    url = r.get("rawUrl") or r.get("url") or ""
    gens[g["id"]] = {"id": g["id"], "type": g.get("type", ""), "status": g.get("status", ""), "model": g.get("model", ""),
                     "prompt": pr[:220], "url": url if url.startswith("https://") else "", "created": g["createdAt"]}
for g in gens.values():
    if g["status"] == "completed" and g["url"]:
        s.setdefault("jobs", {})[g["id"]] = g["url"]
s["generations"] = sorted(gens.values(), key=lambda g: -g["created"])
s["fetched_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump(s, open(state_p, "w"), indent=1, ensure_ascii=False)
active = [g for g in s["generations"] if g["status"] not in ("completed", "failed", "nsfw", "ip_detected", "cancelled")]
print(f"{len(s['generations'])} generations since start; active: {len(active)}")
for g in active:
    print("  ACTIVE", g["type"], g["model"], g["id"][:8], g["status"])
need = [g["id"] for g in s["generations"] if g["type"] == "video" and g["status"] == "completed" and g["id"] not in s.get("media", {})]
print("videos needing upload:", need)
