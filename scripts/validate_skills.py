#!/usr/bin/env python3
"""Validate the skills in this repository. Standard library only.

Checks: SKILL.md exists, frontmatter has a valid name and description, name matches
the folder, description length, and that every local reference or link resolves.

Usage: python3 scripts/validate_skills.py [repository root]
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

MAX_NAME = 64
MAX_DESCRIPTION = 1023  # house rule: under 1024 characters
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
KEY_RE = re.compile(r"([A-Za-z_][\w-]*):(?:[ \t]+(.*))?$")
LINK_RE = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
REF_RE = re.compile(r"(?<![\w/.-])references/[\w./-]+\.\w+")
FENCE_RE = re.compile(r"^(```|~~~).*?^\1[^\n]*$", re.M | re.S)


def parse_frontmatter(text):
    """Return (fields, error). Supports plain, quoted and block (> or |) values."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, "file must start with '---'"
    try:
        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration:
        return {}, "frontmatter is not closed with '---'"
    fields, key = {}, None
    for number, line in enumerate(lines[1:end], 2):
        if not line.strip():
            continue
        if line[0] in " \t":
            if key is None:
                return {}, f"line {number}: unexpected indentation"
            fields[key] = (fields[key] + " " + line.strip()).strip()
            continue
        match = KEY_RE.match(line)
        if not match:
            return {}, f"line {number}: expected 'key: value'"
        key, value = match.group(1), (match.group(2) or "").strip()
        if key in fields:
            return {}, f"line {number}: duplicate key '{key}'"
        if re.fullmatch(r"[>|][+-]?", value):
            value = ""
        elif len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        elif ": " in value or " #" in value:
            return {}, f"line {number}: quote the value or use a '>' block"
        fields[key] = value
    return fields, None


def check_skill(folder):
    skill = folder / "SKILL.md"
    if not skill.is_file():
        return ["missing SKILL.md"]
    text = skill.read_text(encoding="utf-8")
    fields, error = parse_frontmatter(text)
    if error:
        return [error]
    errors = []
    name, description = fields.get("name", ""), fields.get("description", "")
    if not name:
        errors.append("missing name")
    else:
        if not NAME_RE.fullmatch(name) or len(name) > MAX_NAME:
            errors.append(f"name '{name}' must be kebab-case, up to {MAX_NAME} characters")
        if name != folder.name:
            errors.append(f"name '{name}' does not match folder '{folder.name}'")
    if not description:
        errors.append("missing description")
    if len(description) > MAX_DESCRIPTION:
        errors.append(f"description has {len(description)} characters, limit {MAX_DESCRIPTION}")
    if "<" in description or ">" in description:
        errors.append("description contains angle brackets")

    texts = {p: p.read_text(encoding="utf-8") for p in sorted(folder.rglob("*.md"))}
    mentioned = set()
    for path, content in texts.items():
        for ref in sorted(set(REF_RE.findall(content))):
            mentioned.add((folder / ref).resolve())
            if not (folder / ref).is_file():
                errors.append(f"{path.relative_to(folder)}: dead reference {ref}")
    for path in sorted((folder / "references").rglob("*")):
        if path.is_file() and path.resolve() not in mentioned:
            errors.append(f"{path.relative_to(folder)} is never mentioned")
    return errors


def check_links(root):
    errors = []
    for path in sorted(root.rglob("*.md")):
        if ".git" in path.relative_to(root).parts:
            continue
        content = FENCE_RE.sub("", path.read_text(encoding="utf-8"))
        for target in LINK_RE.findall(content):
            if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                continue
            if not (path.parent / unquote(target.split("#")[0])).exists():
                errors.append(f"{path.relative_to(root)}: dead link {target}")
    return errors


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    skills = root / "skills"
    folders = sorted(p for p in skills.iterdir() if p.is_dir()) if skills.is_dir() else []
    if not folders:
        print(f"No skills found in {skills}")
        return 1
    failed = False
    for folder in folders:
        errors = check_skill(folder)
        failed |= bool(errors)
        print(f"{'FAIL' if errors else 'ok':4} {folder.name}")
        for error in errors:
            print(f"     - {error}")
    for error in check_links(root):
        failed = True
        print(f"FAIL {error}")
    print("Validation failed" if failed else f"{len(folders)} skills valid")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
