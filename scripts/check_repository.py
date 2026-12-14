#!/usr/bin/env python3
"""Verify tracked-file integrity and repository-local Markdown links."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
GENERATED = {"provenance/FILE_MANIFEST.tsv", "provenance/SHA256SUMS.txt"}

def inventory():
    names = subprocess.check_output(
        ["git", "-C", str(ROOT), "ls-files", "-z"]
    ).decode("utf-8").split("\0")
    paths = sorted(name for name in names if name and name not in GENERATED)
    missing = [name for name in paths if not (ROOT / name).is_file()]
    if missing:
        raise ValueError("Tracked files missing (stage deletions first): " + repr(missing))
    return paths

def local_links(paths):
    errors = []
    for name in paths:
        if not name.endswith(".md"):
            continue
        file = ROOT / name
        fence = chr(96) * 3
        text = re.sub(r"(?ms)^ *" + fence + r".*?^ *" + fence + r"[^\n]*", "", file.read_text(encoding="utf-8"))
        targets = re.findall(r"!?\[[^\]\n]*\]\(([^)\n]+)\)", text)
        targets += re.findall(r'<(?:img|a)\b[^>]*?(?:src|href)=["\']([^"\']+)["\']', text)
        for target in targets:
            target = target.strip().split(' "')[0].strip("<>")
            if not target or target.startswith("#") or urlsplit(target).scheme:
                continue
            target = unquote(target.split("#", 1)[0].split("?", 1)[0])
            if not target:
                continue
            resolved = (file.parent / target).resolve()
            if not resolved.is_relative_to(ROOT):
                errors.append(f"{name}: link outside repository: {target}")
            elif not resolved.exists():
                errors.append(f"{name}: missing link: {target}")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Refresh inventory from staged file list.")
    args = parser.parse_args()
    paths = inventory()
    manifest = "path\tbytes\n" + "".join(f"{p}\t{(ROOT / p).stat().st_size}\n" for p in paths)
    sums = "".join(f"{hashlib.sha256((ROOT / p).read_bytes()).hexdigest()}  {p}\n" for p in paths)
    errors = local_links(paths)
    for name, expected in [("provenance/FILE_MANIFEST.tsv", manifest), ("provenance/SHA256SUMS.txt", sums)]:
        file = ROOT / name
        if args.write:
            file.write_text(expected, encoding="utf-8")
        elif not file.exists() or file.read_text(encoding="utf-8") != expected:
            errors.append(f"Inventory mismatch: {name}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"PASS: {len(paths)} tracked files; inventories and local Markdown links verified.")

if __name__ == "__main__":
    main()
