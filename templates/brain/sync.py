#!/usr/bin/env python3
"""Đồng bộ vault Obsidian (bộ não thứ hai) -> payload JSON cho Space.

Vault là nguồn duy nhất, Space chỉ hiển thị. Chỉ dùng stdlib.
Chạy: python3 sync.py [--dry-run]
In ra JSON: {changed, notes_total, notes_synced, blocked_lines}
"""
import argparse, hashlib, json, re, sys
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent
def _vault_path():
    try:
        m = json.loads((BASE / "mapping.json").read_text(encoding="utf-8"))
        return Path(m.get("vault", "~/workspace/second-brain")).expanduser()
    except Exception:
        return Path.home() / "workspace" / "second-brain"
VAULT = _vault_path()
PAYLOADS = BASE / "payloads"
CHUNK_LIMIT = 20 * 1024

# --- quét secret theo dòng: từ khóa kèm giá trị, hoặc chuỗi dài bất thường ---
KW = r"(?<![\w-])(?:mật khẩu|password|passwd|token|api[ _-]?key|khóa riêng|private key|otp|secret)(?![\w-])"
SECRET_RES = [
    re.compile(rf"(?i){KW}[^\n0-9/:]{{0,20}}?[:=]\s*\S{{4,}}"),
    re.compile(rf"(?i){KW}\s+(?:là|is)\s+\S{{4,}}"),
    re.compile(rf"(?i){KW}\b[^\n]{{0,20}}?[\"'`][^\"'`]{{4,}}[\"'`]"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\b0x[0-9a-fA-F]{32,}\b"),
    re.compile(r"\b[0-9a-fA-F]{40,}\b"),
]
B64_RE = re.compile(r"[A-Za-z0-9+/]{40,}={0,2}")
LOG_CODE_RE = re.compile(r"^- Log và code:")
# Hash/commit ghi nhãn rõ ràng (hash/sha/commit + chuỗi hex) là dấu vân tay
# nội dung hoặc mã commit công khai, không phải secret: gỡ đúng cụm đó trước
# khi quét, phần còn lại của dòng vẫn bị quét (token/mật khẩu kèm theo vẫn chặn).
LABELED_HASH_RE = re.compile(
    r"(?i)\b(?:commit(?:\s+(?:github|gitlab))?(?:\s+(?:hash|sha))?"
    r"|hash|sha(?:-?256|-?1)?|md5)\b\s*[:=]?\s*[\"'`]?"
    r"[0-9a-f]{7,128}\b[\"'`]?")

def is_secret(line):
    line = LABELED_HASH_RE.sub(" ", line)
    if any(r.search(line) for r in SECRET_RES):
        return True
    for tok in B64_RE.findall(line):
        if "/" in tok and "+" not in tok:
            continue  # đường dẫn file, không phải base64
        if (any(c.isdigit() for c in tok) and any(c.isupper() for c in tok)
                and any(c.islower() for c in tok)):
            return True
    return False

def canonical(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":")).encode("utf-8")

def sha(obj):
    return hashlib.sha256(canonical(obj)).hexdigest()

def parse_note(path, rel):
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    meta, body_start = {}, 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                body_start = i + 1
                break
            m = re.match(r"^([\w-]+):\s*(.*)$", lines[i])
            if m:
                meta[m.group(1)] = m.group(2).strip()
    blocked, kept = [], []
    for i in range(body_start, len(lines)):
        line = lines[i]
        if LOG_CODE_RE.match(line):
            continue  # đường dẫn log/code chỉ ở vault, không lên Space
        if is_secret(line):
            blocked.append({"file": rel, "line": i + 1})
            continue
        kept.append(line)
    body = "\n".join(kept).strip("\n")
    title = meta.get("title", "")
    if not title:
        m = re.search(r"(?m)^#\s+(.+)$", body)
        title = m.group(1).strip() if m else Path(rel).stem
    return {"meta": meta, "title": title, "body": body, "blocked": blocked}

STATUS_FIELDS = {
    "Hiện tại": "status", "Đang làm": "doing", "Còn nợ / chờ quyết": "debt",
    "Quyết định gần nhất": "decisions", "Lỗi đang mở": "open_errors",
    "Mốc gần nhất": "milestones",
}

def extract_status(body):
    out = {v: [] for v in STATUS_FIELDS.values()}
    in_section = False
    for line in body.split("\n"):
        if line.startswith("## "):
            in_section = line.strip() == "## Trạng thái cho Space"
            continue
        if not in_section:
            continue
        m = re.match(r"^- (.+?):\s*(.*)$", line)
        if m and m.group(1) in STATUS_FIELDS:
            items = [s.strip() for s in m.group(2).split("; ") if s.strip()]
            out[STATUS_FIELDS[m.group(1)]] = items
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true",
                    help="chỉ in kết quả, không ghi payload/state/log")
    args = ap.parse_args()

    mapping = json.loads((BASE / "mapping.json").read_text(encoding="utf-8"))
    all_md = sorted(p for p in VAULT.rglob("*.md"))
    notes, blocked_all = {}, []
    for p in all_md:
        rel = p.relative_to(VAULT).as_posix()
        if rel.startswith("00-muc-luc/mau/"):
            continue  # khuôn mẫu, không đồng bộ
        note_id = rel[:-3]
        parsed = parse_note(p, rel)
        blocked_all += parsed["blocked"]
        notes[note_id] = {
            "id": note_id, "path": rel, "title": parsed["title"],
            "group": rel.split("/")[0],
            "updated": parsed["meta"].get("updated", ""),
            "body": parsed["body"], "_raw_links": re.findall(
                r"\[\[([^\]|#]+)(?:#[^\]|]*)?(?:\|[^\]]*)?\]\]", parsed["body"]),
        }
    by_basename = {}
    for nid in notes:
        by_basename.setdefault(nid.rsplit("/", 1)[-1], []).append(nid)
    for nid, n in notes.items():
        links = []
        for raw in n.pop("_raw_links"):
            t = raw.strip()
            if t.endswith(".md"):
                t = t[:-3]
            if "/" not in t and len(by_basename.get(t, [])) == 1:
                t = by_basename[t][0]
            if t != nid and t not in links:
                links.append(t)
        n["links"] = links
        n["hash"] = sha({k: n[k] for k in
                         ("id", "path", "title", "group", "updated", "body", "links")})

    # projects theo Space đích
    projects_by_space = {}
    for key, cfg in mapping["projects"].items():
        nid = cfg["note"]
        if nid not in notes:
            print(f"LỖI: mapping {key} -> {nid} không có trong vault", file=sys.stderr)
            return 1
        n = notes[nid]
        entry = {"key": key, "note_id": nid, "note_path": n["path"],
                 "note_title": n["title"], "updated": n["updated"],
                 "space": cfg["space"], "mang": cfg.get("mang", cfg["space"]),
                 "dau_muc": cfg.get("dau_muc", "")}
        entry.update(extract_status(n["body"]))
        projects_by_space.setdefault(cfg["space"], {})[key] = entry

    # Văn phòng ảo (nếu mapping có "office"): cùng payload bộ não thứ hai,
    # mọi dự án + cấu trúc Space. Action saveBrainSnapshot của Văn phòng nhận
    # generatedAt, không nhận schema: payload sinh đúng schema action để
    # đẩy nguyên văn JSON, không đổi trường tay.
    office = mapping.get("office", {})
    payloads_office = None
    if office.get("space"):
        all_projects = {}
        for space_projects in projects_by_space.values():
            all_projects.update(space_projects)
        floors, seen = [], {}
        for e in all_projects.values():
            fk = (e["mang"], e["dau_muc"])
            if fk not in seen:
                seen[fk] = {"mang": e["mang"], "dau_muc": e["dau_muc"], "projects": []}
                floors.append(seen[fk])
            seen[fk]["projects"].append(e["key"])
        rooms = [{"key": e["key"], "mang": e["mang"], "dau_muc": e["dau_muc"],
                  "title": e["note_title"], "sub_seats": 4,
                  "area_units": 2 + min(len(e.get("doing", [])), 4)}
                 for e in all_projects.values()]
        office_basis = {"schema": 1, "projects": all_projects, "floors": floors,
                        "rooms": rooms}
        payloads_office = (f"{office['space']}.json",
                           {"generatedAt": None, "hash": sha(office_basis),
                            "projects": all_projects, "floors": floors,
                            "rooms": rooms}, office_basis)

    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    payloads = {}  # slug -> (filename, content_dict, hash_basis)
    viewer = mapping.get("viewer_space", "muc-xem-bo-nao")
    for space in sorted({c["space"] for c in mapping["projects"].values()} - {viewer}):
        basis = {"schema": 1, "projects": projects_by_space.get(space, {})}
        payloads[space] = (f"{space}.json",
                           {"schema": 1, "generated_at": generated_at,
                            "hash": sha(basis), "projects": basis["projects"]},
                           basis)

    if payloads_office:
        fn, content, basis = payloads_office
        content["generatedAt"] = generated_at
        payloads[mapping["office"]["space"]] = (fn, content, basis)
    # Khu xem bộ não thứ hai: meta + notes chia chunk <= 20KB
    ordered = [notes[k] for k in sorted(notes)]
    chunks, cur = [], []
    for n in ordered:
        trial = cur + [n]
        size = len(json.dumps({"notes": trial}, ensure_ascii=False,
                              separators=(",", ":")).encode("utf-8"))
        if cur and size > CHUNK_LIMIT:
            chunks.append(cur)
            cur = [n]
        else:
            cur = trial
    if cur:
        chunks.append(cur)
    chunk_files = []
    for i, chunk in enumerate(chunks, 1):
        slug = f"{viewer}-notes-{i:02d}"
        chunk_files.append(f"{slug}.json")
        payloads[slug] = (f"{slug}.json", {"notes": chunk}, {"notes": chunk})
    meta_basis = {"schema": 1,
                  "projects": projects_by_space.get(viewer, {}),
                  "notes_total": len(ordered), "notes_chunks": chunk_files}
    payloads[f"{viewer}-meta"] = (
        f"{viewer}-meta.json",
        {"schema": 1, "generated_at": generated_at, "hash": sha(meta_basis),
         "projects": meta_basis["projects"], "notes_total": len(ordered),
         "notes_chunks": chunk_files},
        meta_basis)

    hashes = {slug: sha(basis) for slug, (_, _, basis) in payloads.items()}
    state_path = BASE / "state.json"
    old = {}
    if state_path.exists():
        old = json.loads(state_path.read_text(encoding="utf-8"))
    changed = sorted([s for s, h in hashes.items() if old.get(s) != h]
                     + [s for s in old if s not in hashes])

    if not args.dry_run:
        PAYLOADS.mkdir(exist_ok=True)
        keep = set()
        for slug, (fname, content, _) in payloads.items():
            keep.add(fname)
            (PAYLOADS / fname).write_text(
                json.dumps(content, ensure_ascii=False, indent=1)
                if "notes" not in content or "schema" in content
                else json.dumps(content, ensure_ascii=False, separators=(",", ":")),
                encoding="utf-8")
        for f in PAYLOADS.glob("*.json"):
            if f.name not in keep:
                f.unlink()
        state_path.write_text(json.dumps(hashes, ensure_ascii=False, indent=1,
                                         sort_keys=True), encoding="utf-8")
        with open(BASE / "sync.log", "a", encoding="utf-8") as log:
            for b in blocked_all:
                log.write(f"{b['file']}:{b['line']}\n")

    print(json.dumps({"changed": changed, "notes_total": len(all_md),
                      "notes_synced": len(notes), "blocked_lines": blocked_all},
                     ensure_ascii=False))
    return 0

if __name__ == "__main__":
    sys.exit(main())
