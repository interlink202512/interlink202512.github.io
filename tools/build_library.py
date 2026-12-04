# -*- coding: utf-8 -*-
# files/ 폴더를 훑어 library.json 을 만든다. (GitHub Actions 가 files/ 가 바뀔 때마다 실행)
import os, re, json, subprocess, datetime
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = os.path.join(ROOT, "files")
PRODUCTS = ["CMCS", "PCCS", "AVMS", "AVAS", "DMRS"]
PREFIX = {"cmcs": "CMCS", "pccs": "PCCS", "itp": "PCCS", "avms": "AVMS", "avas": "AVAS", "dmrs": "DMRS", "sys": "DMRS"}
LABEL = {"manual": "사용 설명서", "leaflet": "리플릿", "guide": "설치 안내", "etc": ""}
TYPE_WORDS = {"manual": ("manual", "설명서"), "leaflet": ("leaflet", "리플릿", "소개서", "brochure", "catalog"), "guide": ("guide", "install", "설치")}
SKIP_EXT = {".txt", ".md", ".json"}
VER_RE = re.compile(r"(?:^|[_\-\s])v?(\d+(?:\.\d+){1,3})(?=$|[_\-\s])", re.I)


def git_date(path):
    try:
        r = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path], cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
    except OSError:
        pass
    return datetime.date.fromtimestamp(os.path.getmtime(path)).isoformat()


def type_of(parts, base):
    for p in parts:
        if p.lower() in LABEL:
            return p.lower()
    low = base.lower()
    for t, words in TYPE_WORDS.items():
        if any(w in low for w in words):
            return t
    return "etc"


def product_of(parts, base):
    for p in parts:
        if p.upper() in PRODUCTS:
            return p.upper()
    low = base.lower()
    for k, v in PREFIX.items():
        if low.startswith(k):
            return v
    return ""


def title_of(base, ver, typ):
    t = base
    if ver:
        t = VER_RE.sub(" ", t, count=1)
    if re.search(r"[가-힣]", t):
        return re.sub(r"\s+", " ", t.replace("_", " ")).strip()
    for w in TYPE_WORDS.get(typ, ()):
        t = re.sub(w, " ", t, flags=re.I)
    t = re.sub(r"\s+", " ", re.sub(r"[_\-]+", " ", t)).strip()
    lab = LABEL.get(typ, "")
    return (t + " " + lab).strip() or lab or base


groups = {}
for dp, dn, fn in os.walk(FILES):
    dn[:] = sorted(d for d in dn if not d.startswith("."))
    for f in sorted(fn):
        base, ext = os.path.splitext(f)
        if f.startswith(".") or ext.lower() in SKIP_EXT:
            continue
        if ext.lower() == ".enc":  # 암호화된 자료: x.pdf.enc → 이름은 x, 종류는 PDF
            base = os.path.splitext(base)[0]
        groups.setdefault((dp, base), []).append(f)

items = []
for (dp, base), fl in groups.items():
    rel = os.path.relpath(dp, FILES)
    parts = [] if rel == "." else rel.replace("\\", "/").split("/")
    m = VER_RE.search(base)
    ver = m.group(1) if m else ""
    typ = type_of(parts, base)
    order = {".pdf": 0, ".html": 1, ".htm": 1}
    def inner(x):
        return x[:-4] if x.lower().endswith(".enc") else x
    fl.sort(key=lambda x: (order.get(os.path.splitext(inner(x))[1].lower(), 9), x))
    files, date = [], ""
    for f in fl:
        p = os.path.join(dp, f)
        url = "/".join(["files"] + [quote(x) for x in parts] + [quote(f)])
        enc = f.lower().endswith(".enc")
        ent = {"label": os.path.splitext(inner(f))[1][1:].upper() or "FILE", "url": url, "size": os.path.getsize(p) - (32 if enc else 0)}
        if enc:
            ent["enc"] = True
            ent["name"] = inner(f)
        files.append(ent)
        d = git_date(p)
        date = max(date, d)
    desc = ""
    tp = os.path.join(dp, base + ".txt")
    if os.path.isfile(tp):
        desc = open(tp, encoding="utf-8-sig").read().strip().splitlines()[0] if open(tp, encoding="utf-8-sig").read().strip() else ""
    items.append({"title": title_of(base, ver, typ), "product": product_of(parts, base), "type": typ, "ver": ver, "date": date, "desc": desc, "files": files})

items.sort(key=lambda i: (i["date"], i["title"]), reverse=True)
out = os.path.join(ROOT, "library.json")
text = json.dumps(items, ensure_ascii=False, indent=1) + "\n"
old = open(out, encoding="utf-8").read() if os.path.exists(out) else ""
if old != text:
    open(out, "w", encoding="utf-8", newline="\n").write(text)
print("자료 %d건" % len(items))
