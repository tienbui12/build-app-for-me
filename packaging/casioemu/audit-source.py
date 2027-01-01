#!/usr/bin/env python3
"""Record build switches across tracked upstream files, before applying our patch."""
from pathlib import Path
import re
import subprocess
import sys

root, output = map(Path, sys.argv[1:])
output.mkdir(parents=True, exist_ok=True)
files = subprocess.check_output(["git", "ls-files", "--recurse-submodules", "-z"], cwd=root).decode().split("\0")
pattern = re.compile(r"^\s*#\s*(?:if|ifdef|ifndef|define|undef)\b|\b(?:option|cmake_dependent_option)\s*\(|CACHE BOOL|\b(?:false|OFF)\b")
lines = []
scanned = []
for name in sorted(files):
    path = root / name
    if not path.is_file() or (path.suffix.lower() not in {".c", ".cc", ".cpp", ".h", ".hpp", ".cmake", ".mk", ".cs"} and path.name != "CMakeLists.txt"):
        continue
    source = path.read_text(encoding="utf-8-sig", errors="replace")
    scanned.append(name)
    for number, line in enumerate(source.splitlines(), 1):
        if pattern.search(line):
            lines.append(f"{name}:{number}: {line}")
(output / "source-switch-inventory.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
(output / "scanned-source-files.txt").write_text("\n".join(scanned) + "\n", encoding="utf-8")
print(f"Scanned {len(scanned)} source/build files; recorded {len(lines)} switch/state lines (including dependencies).")
