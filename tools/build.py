#!/usr/bin/env python3
"""Checks the OCEAN toolkit and packs it into dist/ocean.plugin.

python3 tools/build.py           check, then rebuild the package
python3 tools/build.py --check   check only, and fail if the package is out of date
"""
import io
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "ocean"
DIST = ROOT / "dist" / "ocean.plugin"


def problems() -> list[str]:
    found = []
    version = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text("utf-8"))["version"]
    listed = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text("utf-8"))["plugins"][0]["version"]
    if listed != version:
        found.append(f"marketplace.json says version {listed}, plugin.json says {version}")
    if f"Version {version}." not in (PLUGIN / "README.md").read_text("utf-8"):
        found.append(f"plugins/ocean/README.md does not say version {version}")

    copies: dict[str, dict[bytes, list[str]]] = {}
    for skill in sorted((PLUGIN / "skills").iterdir()):
        text = (skill / "SKILL.md").read_text("utf-8")
        if f'version: "{version}"' not in text:
            found.append(f"{skill.name}/SKILL.md does not say version {version}")
        for link in re.findall(r"`((?:references|assets|templates)/[^`]+)`", text):
            if not (skill / link).exists():
                found.append(f"{skill.name}/SKILL.md points to {link}, which is not there")
        for ref in sorted(skill.glob("references/*.md")):
            copies.setdefault(ref.name, {}).setdefault(ref.read_bytes(), []).append(skill.name)
    for name, versions in copies.items():
        if len(versions) > 1:
            groups = " / ".join(", ".join(v) for v in versions.values())
            found.append(f"references/{name} differs between skills: {groups}")
    return found


def files() -> dict[str, bytes]:
    return {p.relative_to(PLUGIN).as_posix(): p.read_bytes() for p in sorted(PLUGIN.rglob("*")) if p.is_file() and p.name != ".DS_Store"}


def pack() -> bytes:
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in files().items():
            # A fixed date, so the same files always give the same package.
            info = zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
    return out.getvalue()


def packed() -> dict[str, bytes]:
    if not DIST.exists():
        return {}
    with zipfile.ZipFile(DIST) as z:
        return {n: z.read(n) for n in z.namelist() if not n.endswith("/")}


def main() -> int:
    found = problems()
    if "--check" in sys.argv and packed() != files():
        found.append("dist/ocean.plugin is out of date: run python3 tools/build.py")
    for line in found:
        print("PROBLEM:", line)
    if found:
        return 1
    if "--check" not in sys.argv:
        DIST.parent.mkdir(exist_ok=True)
        DIST.write_bytes(pack())
        print(f"Built {DIST.relative_to(ROOT)}, {len(files())} files")
    else:
        print("All good")
    return 0


if __name__ == "__main__":
    sys.exit(main())
