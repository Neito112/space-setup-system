#!/usr/bin/env python3
"""Kiểm dữ liệu Space theo template: danh sách cuối đã xác nhận, tên Space khớp tên đã xác nhận, chỉ kind=children mới có thẻ con."""
import json, sys
from pathlib import Path

KINDS = {"content", "children", "document", "pager", "app"}

def check_item(item, path, errors):
    kind = item.get("kind")
    if kind not in KINDS:
        errors.append(f"{path}: kind không hợp lệ {kind!r}")
    children = item.get("children") or []
    if kind == "children" and not children:
        errors.append(f"{path}: kind=children nhưng không có việc con")
    if kind != "children" and children:
        errors.append(f"{path}: có thẻ con nhưng kind={kind} — ấn việc phải hiện nội dung luôn")
    for child in children:
        if isinstance(child, dict):
            check_item(child, f"{path}/{child.get('name')}", errors)

def main():
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    spaces = data.get("spaces") or [data]
    setup = data.get("setup") or {}
    errors = []
    if setup.get("confirmed") is not True:
        errors.append("setup.confirmed chưa true — chưa xác nhận danh sách cuối thì chưa tạo Space")
    confirmed_names = setup.get("confirmed_names") or []
    if not confirmed_names:
        errors.append("setup.confirmed_names trống — chưa có tên Space nào được xác nhận")
    for space in spaces:
        name = space.get("name") or (space.get("space") or {}).get("name")
        if name not in confirmed_names:
            errors.append(f"Space {name!r} không nằm trong danh sách tên đã xác nhận {confirmed_names!r}")
        for head in space.get("heads", []):
            for item in head.get("items", []):
                check_item(item, f"{space.get('slug')}/{head.get('name')}/{item.get('name')}", errors)
    if errors:
        print("\n".join(errors)); return 1
    print("OK: danh sách cuối đã xác nhận, tên Space khớp, dữ liệu đúng khung template")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
