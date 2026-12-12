#!/usr/bin/env python3
"""Tool tra cứu bộ não thứ hai, tiết kiệm thời gian và token vận hành.

Chỉ stdlib, không mạng, không đọc log/code — chỉ đọc ghi chú vault.
  brain.py list                 liệt kê việc/dự án + trạng thái một dòng
  brain.py search <từ khóa>     tìm toàn văn vault (trừ mau/), tối đa 8 kết quả
  brain.py get <tên việc>       bảng tóm tắt một việc; --full in toàn văn
  brain.py status               gom đang làm/còn nợ mọi dự án, gọn một màn
Chỉ mục cache .brain-index.json tự dựng lại khi mtime/size file vault đổi.
"""
import argparse, hashlib, json, re, sys, unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent
VAULT = Path.home() / "workspace" / "second-brain"
INDEX = BASE / ".brain-index.json"
sys.path.insert(0, str(BASE))
from sync import parse_note, extract_status  # noqa: E402

FIELDS = [("Hiện tại", "status"), ("Đang làm", "doing"),
          ("Còn nợ / chờ quyết", "debt"), ("Quyết định gần nhất", "decisions"),
          ("Lỗi đang mở", "open_errors"), ("Mốc gần nhất", "milestones")]

def trunc(s, n):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + "…"

def norm(s):
    s = unicodedata.normalize("NFD", s.lower().replace("đ", "d"))
    return "".join(c for c in s if unicodedata.category(c) != "Mn")

def vault_files():
    out = {}
    for p in sorted(VAULT.rglob("*.md")):
        rel = p.relative_to(VAULT).as_posix()
        if rel.startswith("00-muc-luc/mau/"):
            continue
        st = p.stat()
        out[rel] = {"mtime_ns": st.st_mtime_ns, "size": st.st_size}
    return out

def build_index(files):
    mapping = json.loads((BASE / "mapping.json").read_text(encoding="utf-8"))
    key_by_note = {c["note"]: k for k, c in mapping["projects"].items()}
    notes = {}
    for rel, sig in files.items():
        p = VAULT / rel
        raw = p.read_bytes()
        sig["sha"] = hashlib.sha256(raw).hexdigest()
        parsed = parse_note(p, rel)
        log_code = ""
        for line in raw.decode("utf-8").split("\n"):
            if line.startswith("- Log và code:"):
                log_code = line[len("- Log và code:"):].strip()
        nid = rel[:-3]
        notes[nid] = {
            "id": nid, "path": rel, "title": parsed["title"],
            "group": rel.split("/")[0], "updated": parsed["meta"].get("updated", ""),
            "body": parsed["body"], "summary": extract_status(parsed["body"]),
            "log_code": log_code, "key": key_by_note.get(nid, ""),
            "is_project": rel.startswith("02-du-an/")
            and bool(re.search(r"(?m)^## Trạng thái cho Space$", parsed["body"])),
        }
    idx = {"version": 1, "files": files, "notes": notes}
    INDEX.write_text(json.dumps(idx, ensure_ascii=False), encoding="utf-8")
    return idx

def load_index():
    files = vault_files()
    if INDEX.exists():
        try:
            idx = json.loads(INDEX.read_text(encoding="utf-8"))
            old = {r: {"mtime_ns": s["mtime_ns"], "size": s["size"]}
                   for r, s in idx["files"].items()}
            if old == files:
                return idx
        except (ValueError, KeyError):
            pass
    return build_index(files)

def projects(idx):
    return [n for n in idx["notes"].values() if n["is_project"]]

def cmd_list(idx):
    for n in sorted(projects(idx), key=lambda x: x["id"]):
        cur = n["summary"]["status"][0] if n["summary"]["status"] else "chưa ghi nhận"
        print(f"{n['key'] or n['id'].rsplit('/',1)[-1]:20s} {trunc(cur, 100)}")

def cmd_search(idx, query):
    q = query.lower()
    hits = []
    for n in idx["notes"].values():
        body_l = n["body"].lower()
        count = body_l.count(q)
        title_hit = q in n["title"].lower()
        if count or title_hit:
            hits.append((count + (5 if title_hit else 0), count, n))
    if not hits:
        print(f"Không có kết quả cho '{query}' trong vault.")
        return
    hits.sort(key=lambda h: (-h[0], h[2]["id"]))
    for _, count, n in hits[:8]:
        i = n["body"].lower().find(q)
        if i >= 0:
            snip = trunc(n["body"][max(0, i - 60):i + len(query) + 60], 140)
        else:
            snip = trunc(n["body"], 140)
        print(f"[{n['id']}] {n['title']} ({count} lần khớp)\n  …{snip}…")

def cmd_get(idx, name, full):
    q = norm(name).replace("-", " ").strip()
    best, best_score = None, 0
    for n in projects(idx):
        cands = [n["key"], n["id"].rsplit("/", 1)[-1], n["title"]]
        for c in cands:
            cn = norm(c).replace("-", " ").strip()
            score = 0
            if q == cn:
                score = 100
            elif q in cn or cn in q:
                score = 60
            else:
                qt, ct = set(q.split()), set(cn.split())
                if qt and ct:
                    score = int(50 * len(qt & ct) / max(len(qt), len(ct)))
            if score > best_score:
                best, best_score = n, score
    if best is None or best_score == 0:
        print(f"Không tìm thấy việc '{name}'. Chạy `brain.py list` để xem danh sách.")
        return
    if full:
        print((VAULT / best["path"]).read_text(encoding="utf-8"))
        return
    print(f"# {best['title']}  ({best['key'] or best['id']})")
    print(f"Ghi chú: ~/workspace/second-brain/{best['path']}  ·  cập nhật {best['updated']}")
    for label, field in FIELDS:
        items = best["summary"][field] or ["chưa ghi nhận"]
        print(f"{label}: " + "; ".join(items))
    if best["log_code"]:
        print(f"Log và code phía sau: {best['log_code']}")

def cmd_status(idx):
    for n in sorted(projects(idx), key=lambda x: x["id"]):
        doing = n["summary"]["doing"][0] if n["summary"]["doing"] else "chưa ghi nhận"
        debt = n["summary"]["debt"][0] if n["summary"]["debt"] else "chưa ghi nhận"
        print(f"{n['key'] or n['id'].rsplit('/',1)[-1]:20s} Đang làm: {trunc(doing, 80)} | Còn nợ: {trunc(debt, 80)}")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    s = sub.add_parser("search"); s.add_argument("query", nargs="+")
    g = sub.add_parser("get"); g.add_argument("name", nargs="+")
    g.add_argument("--full", action="store_true")
    sub.add_parser("status")
    args = ap.parse_args()
    idx = load_index()
    if args.cmd == "list":
        cmd_list(idx)
    elif args.cmd == "search":
        cmd_search(idx, " ".join(args.query))
    elif args.cmd == "get":
        cmd_get(idx, " ".join(args.name), args.full)
    elif args.cmd == "status":
        cmd_status(idx)

if __name__ == "__main__":
    main()
