#!/usr/bin/env python3
"""build_reaperpkg.py -- pack the public tree into a .ReaperPkg (REAPER 7.86+).

Runs in the PUBLIC repo (copied there as .github/build_reaperpkg.py), stdlib only:

    python3 .github/build_reaperpkg.py --name theorcd-jsfx --tag v0.2.0 --out dist

The metapackage stub (the plugins/*.jsfx with `MetaPackage: true`) is the manifest:
its `Provides:` list is exactly what the package installs, its `desc:` the NAME, its
`Version:` the VERSION. The stub itself is not installed.

SAME PATH AS REAPACK. Files go to Effects/<--name>/plugins/. ReaPack installs to
Effects/<index.xml name>/plugins/, so when index.xml exists its name must equal
--name. An .RPP stores the JSFX path, so a project opens whichever way the suite was
installed. Installing both ways overwrites the same files: harmless at equal versions.

Fails if the tag is not the stub version, if a provided file is missing, if
plugins/ holds a .jsfx/.jsfx-inc that the stub does not provide, or if index.xml
names another folder.
"""

from __future__ import annotations

import argparse
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

PKG_INFO = "reaper-package-info.txt"


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    raise SystemExit(1)


def find_stub(plugins: Path) -> Path:
    stubs = [
        p
        for p in sorted(plugins.glob("*.jsfx"))
        if any(ln.strip() == "MetaPackage: true" for ln in p.read_text(encoding="utf-8").splitlines())
    ]
    if len(stubs) != 1:
        fail(f"expected one MetaPackage stub in {plugins}, found {len(stubs)}")
    return stubs[0]


def parse_stub(stub: Path) -> tuple[str, str, list[str], list[str]]:
    """(name, version, provided paths, changelog lines)."""
    name = version = None
    provides: list[str] = []
    changelog: list[str] = []
    section = None
    for ln in stub.read_text(encoding="utf-8").splitlines():
        if ln.startswith("desc:"):
            name = ln[len("desc:") :].strip()
        elif ln.lower().startswith("version:"):
            version = ln.split(":", 1)[1].strip()
        elif ln and not ln[0].isspace():
            section = ln.rstrip(":").lower() if ln.endswith(":") else None
        elif section == "provides" and ln.strip():
            entry = ln.strip()
            if entry.startswith("["):
                entry = entry.split("]", 1)[1].strip()
            provides.append(entry)
        elif section == "changelog" and ln.strip():
            changelog.append(ln.strip())
    if not name or not version or not provides:
        fail(f"{stub.name}: missing desc:, Version: or Provides:")
    return name, version, provides, changelog


def check_reapack_name(index: Path, name: str) -> None:
    if not index.is_file():
        return
    indexed = ET.parse(index).getroot().get("name")
    if indexed != name:
        fail(f"{index} name {indexed!r} != --name {name!r}: ReaPack would install elsewhere")


def zip_write(zf: zipfile.ZipFile, arc: str, data: bytes) -> None:
    info = zipfile.ZipInfo(arc, date_time=(1980, 1, 1, 0, 0, 0))
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    zf.writestr(info, data)


def main() -> int:
    ap = argparse.ArgumentParser(description="pack the public tree into a .ReaperPkg")
    ap.add_argument("--root", type=Path, default=Path("."), help="public repo root")
    ap.add_argument("--tag", help="release tag; must equal the stub version, `v` prefix allowed")
    ap.add_argument("--out", type=Path, default=Path("dist"))
    ap.add_argument("--name", required=True, help="install folder: Effects/<name>/plugins/")
    args = ap.parse_args()

    root = args.root.resolve()
    plugins = root / "plugins"
    stub = find_stub(plugins)
    name, version, provides, changelog = parse_stub(stub)

    if args.tag is not None and args.tag.removeprefix("v") != version:
        fail(f"tag {args.tag} does not match {stub.name} Version: {version}")

    for rel in provides:
        if not (plugins / rel).is_file():
            fail(f"provided file missing: plugins/{rel}")
    on_disk = {
        p.relative_to(plugins).as_posix()
        for p in plugins.rglob("*")
        if p.is_file() and p.suffix in (".jsfx", ".jsfx-inc") and p != stub
    }
    if extra := sorted(on_disk - set(provides)):
        fail("not in the stub's Provides:\n  " + "\n  ".join(extra))

    check_reapack_name(root / "index.xml", args.name)
    prefix = f"Effects/{args.name}/plugins"
    info = f'NAME "{name.replace(chr(34), "")}"\nVERSION "{version}"\n'

    args.out.mkdir(parents=True, exist_ok=True)
    out = args.out / f"{name.replace(' ', '-')}-{version}.ReaperPkg"
    with zipfile.ZipFile(out, "w") as zf:
        for rel in provides:
            zip_write(zf, f"{prefix}/{rel}", (plugins / rel).read_bytes())
        zip_write(zf, PKG_INFO, info.encode("utf-8"))

    with zipfile.ZipFile(out) as zf:
        if bad := zf.testzip():
            fail(f"{out}: corrupt member {bad}")
        if len(zf.namelist()) != len(provides) + 1:
            fail(f"{out}: {len(zf.namelist())} members, expected {len(provides) + 1}")

    notes = [ln for ln in changelog if ln.split(" ", 1)[0] == version]
    (args.out / "notes.md").write_text(
        "\n".join(ln.split(" ", 1)[1] for ln in notes if " " in ln) + "\n", encoding="utf-8"
    )

    print(f"wrote {out} ({len(provides)} files under {prefix})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
