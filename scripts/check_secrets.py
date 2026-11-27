#!/usr/bin/env python3
"""Check tracked source files for accidentally committed credentials."""
import re
import subprocess
from pathlib import Path
patterns = {
    "private key": re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "GitHub token": re.compile(rb"(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{70,})"),
    "AWS access key": re.compile(rb"(?:AKIA|ASIA)[A-Z0-9]{16}"),
    "service key": re.compile(rb"sk-(?:proj-|ant-)?[A-Za-z0-9_-]{32,}"),
    "credential URL": re.compile(rb"https?://[^\s/:]+:[^\s/@]{8,}@"),
}
paths = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
findings = []
for name in paths:
    p = Path(name)
    if not name or not p.is_file() or p.is_symlink():
        continue
    if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".pptx", ".mp4", ".dae"}:
        continue
    data = p.read_bytes()
    for kind, pattern in patterns.items():
        if pattern.search(data):
            findings.append((name, kind))
if findings:
    for name, kind in findings:
        print(f"{name}: possible {kind}")
    raise SystemExit(1)
print("Credential scan passed")
