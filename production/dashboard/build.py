#!/usr/bin/env python3
"""Build the Oalgo x Jupiter Incident Production HQ dashboard.

Gathers data from the repo (BIBLE caps, LEDGER, ASSETS, scripts/ep01.md, qc/, git log)
plus state.json (session statuses and job result URLs, fetched by the Dashboard session
through MCP tools) and renders index.html with everything embedded. Thumbnails are
downloaded once, shrunk and inlined as data URIs, because artifact pages block remote images.

Usage: python3 production/dashboard/build.py
"""
import base64, io, json, os, re, subprocess, urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
REPO = os.path.dirname(PROD)
THUMBS = os.path.join(HERE, "thumbs")
EP = "ep01"
START_BALANCE = 5153


def sh(*args):
    return subprocess.run(args, cwd=REPO, capture_output=True, text=True).stdout


def read(rel):
    p = os.path.join(PROD, rel)
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""


def table_rows(md, header_start):
    """Rows of the first markdown table whose header line starts with header_start."""
    lines = md.splitlines()
    out, on = [], False
    for ln in lines:
        if not on and ln.startswith(header_start):
            on = True
            continue
        if on:
            if not ln.startswith("|"):
                break
            if re.match(r"^\|[-\s|]+\|$", ln):
                continue
            out.append([c.strip() for c in ln.strip().strip("|").split("|")])
    return out


def section(md, title):
    m = re.search(r"^## " + re.escape(title) + r".*?$(.*?)(?=^## |\Z)", md, re.S | re.M)
    return m.group(1) if m else ""


def iso(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def first_commit_adding(rel):
    out = sh("git", "log", "--diff-filter=A", "--format=%cI", "--", rel).split()
    return iso(out[-1]) if out else None


def last_commit(rel):
    out = sh("git", "log", "-1", "--format=%cI", "--", rel).split()
    return iso(out[0]) if out else None


# ---------- thumbnails ----------
def thumb(job_id, url, width=520):
    os.makedirs(THUMBS, exist_ok=True)
    path = os.path.join(THUMBS, job_id + ".jpg")
    if not os.path.exists(path) and url:
        try:
            from PIL import Image
            raw = urllib.request.urlopen(url, timeout=60).read()
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            im.thumbnail((width, width * 2))
            im.save(path, "JPEG", quality=78, optimize=True)
        except Exception as e:  # network or decode failure: show a placeholder
            print("thumb failed", job_id, e)
            return None
    if os.path.exists(path):
        return "data:image/jpeg;base64," + base64.b64encode(open(path, "rb").read()).decode()
    return None


# ---------- ledger ----------
def ledger():
    md = read("LEDGER.md")
    times = {}
    blame = sh("git", "blame", "--line-porcelain", "--", "production/LEDGER.md")
    t = None
    for ln in blame.splitlines():
        if ln.startswith("committer-time "):
            t = int(ln.split()[1])
        elif ln.startswith("\t"):
            times.setdefault(ln[1:], t)
    rows = []
    for r in table_rows(md, "| Date"):
        if len(r) < 7:
            continue
        raw = "|" + "|".join(" " + c + " " for c in r) + "|"
        ts = None
        for k, v in times.items():
            if k.strip() == raw.strip() or (r[6] and r[6] in k and r[3] in k):
                ts = v
                break
        m = re.match(r"\s*([0-9]+(?:\.[0-9]+)?)", r[5])
        cr = float(m.group(1)) if m else None
        rows.append({"date": r[0], "session": r[1], "stage": r[2], "what": r[3], "model": r[4],
                     "credits": cr, "credits_raw": r[5], "job": r[6],
                     "time": datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if ts else None})
    return rows


def bucket_of(stage):
    s = stage.lower()
    if "sheet" in s: return "sheets"
    if "pilot" in s: return "pilot"
    if "research" in s: return "research"
    if "retake" in s: return "retakes"
    if "still" in s: return "stills"
    if "clip" in s or "video" in s: return "clips"
    if "voice" in s or "lip" in s: return "voice"
    return "other"


# ---------- assets ----------
def assets(state):
    md = read("ASSETS.md")
    sheets = []
    for r in table_rows(section(md, "Character sheets"), "| Character"):
        if len(r) < 5: continue
        st = r[4].lower()
        status = ("approved" if st.startswith("approved") else "rejected" if ("reject" in st or "fail" in st)
                  else "superseded" if "supersed" in st else "reference" if st.startswith("reference") else "pending")
        if status == "reference":
            continue  # user uploads, not generations: no result URL to show
        qc = state.get("sheet_qc", {}).get(r[3], [None, ""])
        sheets.append({"character": r[0], "picture": re.sub(r"\*\*|\s*\(.*\)", "", r[1]).strip(), "model": r[2], "job": r[3], "status": status,
                       "status_text": r[4], "qc": qc[0], "qc_text": qc[1],
                       "img": thumb(r[3], state["jobs"].get(r[3]))})
    stills = {r[1].zfill(2): {"job": r[2], "status": r[3]} for r in table_rows(section(md, "Shot stills"), "| Ep")
              if len(r) >= 4 and r[0].lower().lstrip("ep0") == EP[2:].lstrip("0")}
    clips = {r[1].zfill(2): {"job": r[2], "len": r[3], "status": r[4]} for r in table_rows(section(md, "Video clips"), "| Ep")
             if len(r) >= 5 and r[0].lower().lstrip("ep0") == EP[2:].lstrip("0")}
    voice = table_rows(section(md, "Voice"), "| Item")
    return sheets, stills, clips, voice


def shots(state, stills, clips):
    md = read(f"scripts/{EP}.md")
    title = (re.search(r"^# (.+)$", md, re.M) or [None, ""])[1]
    hm = re.search(r'Hook text on screen:\s*"([^"]+)"', md)
    shots.hook = hm.group(1) if hm else ""
    out = []
    for r in table_rows(md, "| # "):
        if len(r) < 8: continue
        n = r[0].zfill(2)
        st, cl = stills.get(n), clips.get(n)
        out.append({"n": n, "section": r[1].replace("*", ""), "chars": r[2], "loc": r[3], "action": r[4],
                    "line": r[5], "len": r[7],
                    "still": st["status"] if st else None,
                    "img": thumb(st["job"], state["jobs"].get(st["job"]), 300) if st else None,
                    "clip": cl["status"] if cl else None,
                    "video": state.get("media", {}).get(cl["job"]) if cl else None})
    return title, out


# ---------- qc ----------
def qc_verdict(keyword):
    d = os.path.join(PROD, "qc")
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.startswith(EP) and keyword in f.lower():
            txt = open(os.path.join(d, f), encoding="utf-8").read()
            vs = re.findall(r"VERDICT[^A-Z]*(PASS|FAIL)", txt)
            if not vs:
                tail = txt.strip().splitlines()[-5:]
                vs = ["PASS" for t in tail if "PASS" in t] or ["FAIL" for t in tail if "FAIL" in t]
            v = vs[-1] if vs else None
            return v, last_commit(f"production/qc/{f}")
    return None, None


# ---------- stages ----------
def stages(state, ledger_rows, n_shots, stills, clips):
    S = state["sessions"]
    spent = {}
    for r in ledger_rows:
        spent[bucket_of(r["stage"])] = spent.get(bucket_of(r["stage"]), 0) + (r["credits"] or 0)
    script_end = first_commit_adding(f"production/scripts/{EP}.md")
    q_script, q_script_t = qc_verdict("script")
    q_stills, q_stills_t = qc_verdict("still")
    q_final, q_final_t = qc_verdict("final")
    edit_out = os.path.exists(os.path.join(PROD, "edit", "out", f"{EP}.mp4"))
    defs = [
        ("Script", "Script Writer", "Meme research and the shot list", spent.get("research", 0) - 0),
        ("Script QC", "QC Checker", "Rules and bible check", 0),
        ("Images", "Image Generator", "Character sheets, then one still per shot", spent.get("sheets", 0) + spent.get("stills", 0)),
        ("Stills QC", "QC Checker", "Faces, suits and props consistent", 0),
        ("Video", "Video Creator", "One Veo 3.1 clip per still", spent.get("clips", 0) + spent.get("retakes", 0)),
        ("Voice", "Voice & Lip Sync", "Oalgo's Cantina voice, lip sync fixes", spent.get("voice", 0)),
        ("Editor", "Editor", "Captions, watermark, ads, music, export", 0),
        ("Final QC", "QC Checker", "Final checklist, caption, hashtags", 0),
    ]
    done = [bool(script_end), q_script == "PASS",
            n_shots > 0 and len(stills) >= n_shots, q_stills == "PASS",
            n_shots > 0 and len(clips) >= n_shots, False, edit_out, q_final == "PASS"]
    ends = [script_end, q_script_t, None, q_stills_t, None, None, last_commit(f"production/edit/out/{EP}.mp4") if edit_out else None, q_final_t]
    fail = [False, q_script == "FAIL", False, q_stills == "FAIL", False, False, False, q_final == "FAIL"]
    out, prev_end = [], None
    for i, (name, owner, desc, cr) in enumerate(defs):
        ov = state.get("stage_overrides", {}).get(name, {})
        st = "done" if done[i] else "waiting"
        start = None
        if not done[i]:
            if i == 0 or (i > 0 and out[i - 1]["status"] == "done"):
                st = "working"
            if i == 2 and spent.get("sheets", 0) > 0:  # sheets start early, in parallel with the script
                st = "working"
            if fail[i]:
                st = "blocked"
        if S.get(owner, {}).get("bucket") == "blocked" and st == "working":
            st = "blocked"
        if i in (0, 2):
            start = S.get(owner, {}).get("created_at")
        elif st != "waiting":
            start = prev_end
        st = ov.get("status", st)
        start = ov.get("start", start)
        end = ov.get("end", ends[i] if st == "done" else None)
        out.append({"name": name, "owner": owner, "desc": desc, "status": st, "start": start, "end": end,
                    "credits": round(cr, 2)})
        prev_end = end
    return out


# ---------- activity ----------
WHO = [("Script Writer", "Script Writer"), ("Editor", "Editor"), ("QC", "QC Checker"), ("Voice", "Voice & Lip Sync"),
       ("Character sheets", "Image Generator"), ("Image", "Image Generator"), ("Video", "Video Creator"),
       ("Dashboard", "Dashboard"), ("Ledger", "Showrunner"), ("Bible", "Showrunner")]


def who_of(msg):
    for pre, who in WHO:
        if msg.startswith(pre):
            rest = msg[len(pre):].lstrip(": ").strip()
            return who, (rest[:1].upper() + rest[1:]) if pre not in ("Character sheets",) else msg
    if "Veo" in msg: return "Video Creator", msg
    return "Showrunner", msg


def activity(ledger_rows, since):
    ev = []
    for ln in sh("git", "log", "--format=%h|%cI|%s", f"--since={since}").splitlines():
        h, t, s = ln.split("|", 2)
        if s.startswith("Merge "): continue
        who, text = who_of(s)
        ev.append({"t": iso(t), "kind": "commit", "who": who, "text": text, "ref": h})
    for r in ledger_rows:
        if r["time"]:
            c = r["credits_raw"]
            cr = r["credits"]
            ev.append({"t": r["time"], "kind": "credits", "who": r["session"], "text": r["what"],
                       "ref": (f"{cr:g} cr" if cr is not None else c)})
    ev.sort(key=lambda e: e["t"], reverse=True)
    return ev[:15]


# ---------- live studio snapshot ----------
MEDIA = os.path.join(HERE, "media")


def video_poster(job_id, url):
    """Poster frame (inlined) plus a small 540p mp4 in media/ for upload as an artifact asset."""
    os.makedirs(MEDIA, exist_ok=True)
    os.makedirs(THUMBS, exist_ok=True)
    poster = os.path.join(THUMBS, job_id + ".jpg")
    small = os.path.join(MEDIA, job_id + ".mp4")
    if url and not (os.path.exists(poster) and os.path.exists(small)):
        try:
            raw = os.path.join(MEDIA, job_id + ".src.mp4")
            open(raw, "wb").write(urllib.request.urlopen(url, timeout=120).read())
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.5", "-i", raw, "-frames:v", "1",
                            "-vf", "scale=300:-2", poster])
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-vf", "scale=-2:540",
                            "-c:v", "libx264", "-crf", "30", "-preset", "veryfast", "-c:a", "aac", "-b:a", "64k",
                            "-movflags", "+faststart", small])
            os.remove(raw)
        except Exception as e:
            print("video failed", job_id, e)
    if os.path.exists(poster):
        return "data:image/jpeg;base64," + base64.b64encode(open(poster, "rb").read()).decode()
    return None


def job_labels():
    """job id -> human label from ASSETS.md rows."""
    md = read("ASSETS.md")
    out = {}
    for r in table_rows(section(md, "Character sheets"), "| Character"):
        if len(r) >= 4: out[r[3]] = f"{r[0]} sheet"
    for r in table_rows(section(md, "Shot stills"), "| Ep"):
        if len(r) >= 3: out[r[2]] = f"{r[0].upper()} shot {r[1]} still"
    for r in table_rows(section(md, "Video clips"), "| Ep"):
        if len(r) >= 3: out[r[2]] = f"{r[0].upper()} shot {r[1]} clip"
    for ln in read("LEDGER.md").splitlines():
        m = re.search(r"([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})", ln)
        if m and m.group(1) not in out:
            c = [x.strip() for x in ln.strip("|").split("|")]
            if len(c) > 3: out[m.group(1)] = c[3][:70]
    return out


def studio(state):
    labels = job_labels()
    media = state.get("media", {})
    out = []
    for g in state.get("generations", []):
        img = vid = None
        if g.get("status") == "completed":
            if g["type"] == "image":
                img = thumb(g["id"], g.get("url"), 360)
            elif g["type"] == "video":
                img = video_poster(g["id"], g.get("url"))
                vid = media.get(g["id"])
        out.append({**g, "label": labels.get(g["id"], ""), "img": img, "video": vid})
    return out, labels


def main():
    state = json.load(open(os.path.join(HERE, "state.json")))
    L = ledger()
    sheets, stills, clips, voice = assets(state)
    title, shot_list = shots(state, stills, clips)
    st = stages(state, L, len(shot_list), stills, clips)
    spent = {}
    for r in L:
        spent[bucket_of(r["stage"])] = round(spent.get(bucket_of(r["stage"]), 0) + (r["credits"] or 0), 2)
    unpriced = [r for r in L if r["credits"] is None]
    total = round(sum(r["credits"] or 0 for r in L), 2)
    caps = [
        {"name": "Character sheets", "spent": spent.get("sheets", 0), "cap": 15, "note": "one-time"},
        {"name": "Pilot test", "spent": spent.get("pilot", 0), "cap": 40, "note": "2 shots, then user review"},
        {"name": "EP01 stills", "spent": spent.get("stills", 0), "cap": 30, "note": "~28 × 1 cr"},
        {"name": "EP01 clips", "spent": spent.get("clips", 0), "cap": 500, "note": "Veo 3.1 fast, 16 per 4 s"},
        {"name": "EP01 retakes", "spent": spent.get("retakes", 0), "cap": 100, "note": "one per shot"},
        {"name": "EP01 voice", "spent": spent.get("voice", 0), "cap": 20, "note": "Cantina voice swap"},
    ]
    ep_total = round(sum(spent.get(k, 0) for k in ("stills", "clips", "retakes", "voice")), 2)
    gens, labels = studio(state)
    data = {
        "built_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "sessions_at": state.get("fetched_at"),
        "start": state["production_start"],
        "final": state.get("final_qc_passed_at"),
        "sessions": {k: {"bucket": v["bucket"], "note": v.get("note", ""), "needs": v.get("needs")} for k, v in state["sessions"].items()},
        "stages": st,
        "credits": {"start": START_BALANCE, "spent": total, "remaining": round(START_BALANCE - total, 2),
                    "research": spent.get("research", 0), "unpriced": len(unpriced), "caps": caps,
                    "episode": {"spent": ep_total, "cap": 650}},
        "sheets": sheets,
        "episode": {"title": title, "hook": getattr(shots, "hook", ""), "shots": shot_list},
        "voice": voice,
        "activity": activity(L, "2026-12-13T07:00:00Z"),
        "needs": state.get("needs", []),
        "gens": gens,
        "labels": labels,
    }
    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(tpl.replace("__DATA__", blob))
    print(f"built index.html: {len(shot_list)} shots, {len(sheets)} sheets, spent {total}, stages:",
          ", ".join(f'{s["name"]}={s["status"]}' for s in st))


if __name__ == "__main__":
    main()
