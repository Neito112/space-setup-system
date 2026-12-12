#!/usr/bin/env python3
"""Kiểm chứng bộ lọc secret của sync.py: hash ghi nhãn qua, secret thật bị chặn."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "sync", Path(__file__).resolve().parent / "sync.py")
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)

HASH = "ac846b478a84fdf991a2637f284280bcd55823c5196d7282a82de6b8b976cae9"
CASES = [
    # (dòng, có phải secret không)
    # Ba ca bắt buộc: commit hash qua, hash payload qua, token giả bị chặn
    ("- Deploy: commit GitHub 0aaf0d6d54954c504ffc748d56a86f635ce29f1b, live nhận mã mới", False),
    (f"- Hiện tại: móc nối payload (13 dự án, hash {HASH})", False),
    ("token: abcdef1234567890", True),
    ("commit: 0aaf0d6d54954c504ffc748d56a86f635ce29f1b", False),
    (f"SHA {HASH}", False),
    (f"- Móc nối: hash `{HASH}`, generated_at `2026-12-12`", False),
    (f"sha256: {HASH}", False),
    ("token: abcdef1234567890", True),
    ("api key = xyz-123456789", True),
    ("mật khẩu là hunter2secret", True),
    (f"hash {HASH} token: abcdef1234567890", True),  # hash qua, token vẫn chặn
    (HASH, True),  # hex dài không nhãn vẫn chặn
    ("-----BEGIN PRIVATE KEY-----", True),
]

failed = 0
for line, expected in CASES:
    got = sync.is_secret(line)
    ok = got == expected
    failed += not ok
    print(f"{'OK ' if ok else 'FAIL'} is_secret={got} mong đợi={expected}: {line[:60]}")
raise SystemExit(1 if failed else 0)
