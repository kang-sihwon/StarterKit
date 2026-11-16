"""Portable starter-kit checks and non-overwriting installation. Python >= 3.11."""
from __future__ import annotations

import argparse
import json
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import tomllib
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]


def safe_path(root: Path, name: str) -> Path:
    if not isinstance(name, str) or not name or "\\" in name or ":" in name:
        raise ValueError(f"Invalid relative path: {name!r}")
    relative = PurePosixPath(name)
    if relative.is_absolute() or any(p in ("", ".", "..") for p in name.split("/")):
        raise ValueError(f"Invalid relative path: {name!r}")
    target = root.joinpath(*relative.parts)
    reject_links(target)
    if not target.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Path escapes root: {name}")
    return target


def reject_links(path: Path) -> None:
    for item in (path, *path.parents):
        if item.is_symlink():
            raise ValueError(f"Symlink is not supported: {item}")
        if item.exists():
            attributes = getattr(item.lstat(), "st_file_attributes", 0)
            if attributes & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0):
                raise ValueError(f"Reparse point is not supported: {item}")


def load_manifest(root: Path) -> list[str]:
    manifest = safe_path(root, "kit-manifest.json")
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Manifest must be a JSON object")
    names = data.get("files")
    if data.get("version") != 1 or not isinstance(names, list) or not names:
        raise ValueError("Invalid manifest version or files")
    seen = set()
    for name in names:
        safe_path(root, name)
        if name.casefold() in seen:
            raise ValueError(f"Duplicate manifest entry: {name}")
        seen.add(name.casefold())
    return names


def skill_files(root: Path, folder: str) -> dict[str, Path]:
    base = safe_path(root, folder)
    if not base.exists():
        return {}
    result = {}
    for path in base.rglob("*"):
        reject_links(path)
        if path.is_file():
            result[path.relative_to(base).as_posix()] = path
    return result


def check_skills(root: Path) -> list[str]:
    canonical = skill_files(root, ".agents/skills")
    mirrors = skill_files(root, ".claude/skills")
    problems = []
    if not canonical:
        problems.append("No canonical skills")
    base = root / ".agents/skills"
    for folder in base.iterdir() if base.exists() else []:
        if folder.is_dir() and not (folder / "SKILL.md").is_file():
            problems.append(f"Missing SKILL.md entrypoint: {folder.name}")
    for name, path in canonical.items():
        if path.name == "SKILL.md":
            text = path.read_text(encoding="utf-8")
            header = re.match(r"\A---\r?\n(.*?)\r?\n---(?:\r?\n|$)", text, re.S)
            if not header:
                problems.append(f"Missing skill header: {name}")
            else:
                skill_name = re.search(r"^name: ([a-z0-9-]+)\s*$", header[1], re.M)
                description = re.search(r"^description: (.+)$", header[1], re.M)
                if (not skill_name or skill_name[1] != path.parent.name
                        or not description or not description[1].strip()):
                    problems.append(f"Invalid skill name/description: {name}")
        mirror = mirrors.get(name)
        if mirror is None or mirror.read_bytes() != path.read_bytes():
            problems.append(f"Skill mirror missing or differs: {name}")
    for name in mirrors.keys() - canonical.keys():
        problems.append(f"Unexpected mirror file (preserved): {name}")
    return problems


def sync(root: Path, write: bool = False) -> list[str]:
    changed = []
    for name, source in skill_files(root, ".agents/skills").items():
        target = safe_path(root, ".claude/skills/" + name)
        if target.exists() and not target.is_file():
            raise ValueError(f"Mirror path is not a file: {target}")
        if not target.exists() or target.read_bytes() != source.read_bytes():
            changed.append(name)
            if write:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(source.read_bytes())
    return changed


def check_links(root: Path, path: Path, exported: set[Path] | None = None) -> list[str]:
    text = re.sub(r"```[^\n]*\n.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    problems = []
    for match in re.finditer(r"\[[^\]]*\]\(([^)]+)\)", text):
        link = match[1].strip("<>")
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", link):
            continue
        file_part = unquote(link.split("#", 1)[0])
        raw_target = path.parent / file_part if file_part else path
        if exported is not None:
            try:
                reject_links(raw_target)
            except ValueError:
                problems.append(f"Link uses unexportable symlink/reparse path: {path.relative_to(root)} -> {link}")
                continue
        target = raw_target.resolve()
        if not target.is_relative_to(root.resolve()):
            problems.append(f"Link escapes kit: {path.relative_to(root)} -> {link}")
        elif not target.exists():
            problems.append(f"Missing link: {path.relative_to(root)} -> {link}")
        elif exported is not None:
            included = target in exported if target.is_file() else any(
                file.is_relative_to(target) for file in exported)
            if not included:
                problems.append(f"Link target not exported: {path.relative_to(root)} -> {link}")
    return problems


def check(root: Path, package: bool = False) -> list[str]:
    names = load_manifest(root)
    problems = check_skills(root)
    exported = {safe_path(root, name).resolve() for name in names} if package else None
    required = {"README.md", "AGENTS.md", "CLAUDE.md", "Docs/README.md",
                "Tools/kit.py", "kit-manifest.json", ".claude/settings.json",
                ".mcp.example.json", ".codex/config.example.toml"}
    for name in required - set(names):
        problems.append(f"Missing required manifest entry: {name}")
    for name in names:
        path = safe_path(root, name)
        if not path.is_file():
            problems.append(f"Missing package file: {name}")
            continue
        try:
            if path.suffix == ".md":
                problems.extend(check_links(root, path, exported))
            elif path.suffix == ".json":
                json.loads(path.read_text(encoding="utf-8"))
            elif path.suffix == ".toml":
                tomllib.loads(path.read_text(encoding="utf-8"))
        except (ValueError, UnicodeError) as error:
            problems.append(f"Invalid file {name}: {error}")
    if not package:
        # Project additions need validation, not automatic inclusion in a reusable export.
        markdown = set((root / "Docs").rglob("*.md"))
        for folder in (".agents/skills", ".claude/skills"):
            markdown.update(path for path in skill_files(root, folder).values()
                            if path.suffix == ".md")
        for path in sorted(markdown):
            reject_links(path)
            if path.relative_to(root).as_posix() not in names:
                problems.extend(check_links(root, path))
    claude = root / "CLAUDE.md"
    if claude.exists() and claude.read_text(encoding="utf-8").strip() != "@AGENTS.md":
        problems.append("CLAUDE.md must import AGENTS.md")
    return problems


def install(source: Path, destination: Path, apply: bool = False,
            validate: bool = True) -> dict[str, list[str]]:
    source = source.absolute()
    destination = destination.absolute()
    reject_links(source)
    reject_links(destination)
    source = source.resolve()
    destination = destination.resolve()
    if destination.is_relative_to(source) or source.is_relative_to(destination):
        raise ValueError("Source and destination must not overlap")
    if validate:
        problems = check(source, package=True)
        if problems:
            raise ValueError("Source check failed: " + "; ".join(problems))
    names = load_manifest(source)
    plan = {"create": [], "keep": []}
    conflicts = []
    payload = {}
    # Preflight the complete batch before creating any target directory.
    for name in names:
        src = safe_path(source, name)
        dst = safe_path(destination, name)
        if not src.is_file():
            raise ValueError(f"Missing source file: {name}")
        payload[name] = src.read_bytes()
        parents = [destination, *dst.parents]
        if any(p.exists() and not p.is_dir() for p in parents):
            conflicts.append(name)
        elif dst.exists():
            if not dst.is_file() or dst.read_bytes() != payload[name]:
                conflicts.append(name)
            else:
                plan["keep"].append(name)
        else:
            plan["create"].append(name)
    if conflicts:
        raise ValueError("Existing file conflict; no files written: " + ", ".join(conflicts))
    if apply:
        for name in plan["create"]:
            dst = safe_path(destination, name)
            dst.parent.mkdir(parents=True, exist_ok=True)
            # Exclusive creation also prevents a late file from being overwritten.
            with dst.open("xb") as stream:
                stream.write(payload[name])
    return plan


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    check_parser = sub.add_parser("check")
    check_parser.add_argument("--package", action="store_true",
                              help="Also require exported Markdown links to stay within the package")
    sync_parser = sub.add_parser("sync")
    sync_parser.add_argument("--write", action="store_true")
    install_parser = sub.add_parser("install")
    install_parser.add_argument("destination", type=Path)
    install_parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        if args.command == "check":
            problems = check(ROOT, package=args.package)
            for problem in problems:
                print(problem, file=sys.stderr)
            print(f"FAIL: {len(problems)} issue(s)" if problems else
                  "PASS: manifest, skill mirrors, local file links, JSON and TOML")
            return 1 if problems else 0
        if args.command == "sync":
            changed = sync(ROOT, args.write)
            print(json.dumps({"write": args.write, "changed": changed}, ensure_ascii=False, indent=2))
        else:
            plan = install(ROOT, args.destination, args.apply)
            print(json.dumps({"apply": args.apply, **plan}, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
