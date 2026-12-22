#!/usr/bin/env python3
"""Build and check the Cowork skill packages in this repository.

Every folder under skills/ becomes dist/<skill-name>.zip. SKILL.md sits at the
ZIP root (no enclosing folder), and the repository's DISCLAIMER.md and LICENSE
(as LICENSE.txt) are added so the disclaimer travels with every download.

Usage:
    python3 tools/build_skill.py              build every skill into dist/
    python3 tools/build_skill.py --check      fail if a skill breaks a rule or dist/ is stale
    python3 tools/build_skill.py <skill-name> build one skill
"""
import argparse
import io
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT, "skills")
DIST_DIR = os.path.join(ROOT, "dist")

# Rules from learn.microsoft.com/en-us/plugins/build-copilot-chat-skills,
# learn.microsoft.com/en-us/copilot/cowork/cowork-customize and .../use-cowork.
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MAX_NAME = 64
MAX_DESCRIPTION = 1024
MAX_SKILL_MD = 20000
MAX_COMPANION_FILES = 20
MAX_ZIP_BYTES = 10 * 1024 * 1024
MAX_UNCOMPRESSED_BYTES = 50 * 1024 * 1024
ALLOWED_EXTENSIONS = {
    ".json", ".xml", ".yaml", ".yml", ".ini", ".config", ".utf8", ".docx", ".doc", ".docm", ".pdf",
    ".ppt", ".pptx", ".ppsm", ".xlsx", ".xls", ".xlsm", ".csv", ".tsv", ".txt", ".rtf", ".md",
    ".html", ".htm", ".png", ".jpg", ".jpeg", ".gif", ".bmp", ".log",
    ".py", ".js", ".mjs", ".cjs", ".ts", ".mts", ".sh", ".bash",
}
TEXT_EXTENSIONS = {".md", ".json", ".xml", ".yaml", ".yml", ".ini", ".config", ".utf8", ".csv", ".tsv",
                   ".txt", ".html", ".htm", ".log", ".py", ".js", ".mjs", ".cjs", ".ts", ".mts", ".sh", ".bash"}
EXTRA_FILES = {"DISCLAIMER.md": "DISCLAIMER.md", "LICENSE.txt": "LICENSE"}
REFERENCE_RE = re.compile(r"`((?:references|scripts|assets)/[^`\s]+|DISCLAIMER\.md|LICENSE\.txt)`")
ZIP_DATE = (1980, 1, 1, 0, 0, 0)


class BuildError(Exception):
    pass


def _ignored(name):
    return name.startswith(".") or name == "__pycache__" or name.endswith(".pyc")


def _unquote(value):
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] == '"':
        return bytes(value[1:-1], "utf-8").decode("unicode_escape").encode("latin-1").decode("utf-8")
    if len(value) >= 2 and value[0] == value[-1] == "'":
        return value[1:-1].replace("''", "'")
    return value


def front_matter(text):
    """Read the simple YAML front matter used by SKILL.md (scalars and block scalars)."""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        raise BuildError("SKILL.md must start with YAML front matter (---)")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise BuildError("SKILL.md front matter is not closed with ---") from None
    fields, i = {}, 1
    while i < end:
        match = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", lines[i])
        i += 1
        if not match:
            continue
        key, value = match.group(1), match.group(2).strip()
        if value[:1] in (">", "|"):
            block = []
            while i < end and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                block.append(lines[i].strip())
                i += 1
            value = (" " if value[0] == ">" else "\n").join(block).strip()
        fields[key] = _unquote(value)
    return fields


def collect(skill_dir):
    """Return the package as a sorted list of (zip path, bytes) and a list of rule violations."""
    name = os.path.basename(skill_dir)
    problems, files = [], {}
    for folder, dirs, names in os.walk(skill_dir):
        dirs[:] = sorted(d for d in dirs if not _ignored(d))
        for file_name in sorted(names):
            if _ignored(file_name):
                continue
            path = os.path.join(folder, file_name)
            arcname = os.path.relpath(path, skill_dir).replace(os.sep, "/")
            extension = os.path.splitext(file_name)[1].lower()
            if arcname in EXTRA_FILES:
                problems.append(f"{arcname} is added from the repository root; remove the copy in the skill folder")
                continue
            if arcname != "SKILL.md" and extension not in ALLOWED_EXTENSIONS:
                problems.append(f"{arcname}: file type {extension or '(none)'} isn't supported by Cowork skills")
                continue
            with open(path, "rb") as handle:
                files[arcname] = handle.read()

    for arcname, source in EXTRA_FILES.items():
        path = os.path.join(ROOT, source)
        if not os.path.isfile(path):
            problems.append(f"{source} is missing from the repository root")
            continue
        with open(path, "rb") as handle:
            files[arcname] = handle.read()

    for arcname, data in files.items():
        if os.path.splitext(arcname)[1].lower() not in TEXT_EXTENSIONS:
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            problems.append(f"{arcname} isn't valid UTF-8")
            continue
        files[arcname] = text.replace("\r\n", "\n").encode("utf-8")

    skill_md = files.get("SKILL.md")
    if skill_md is None:
        problems.append("SKILL.md is missing")
    else:
        text = skill_md.decode("utf-8", errors="replace")
        if len(text) >= MAX_SKILL_MD:
            problems.append(f"SKILL.md has {len(text):,} characters; it must stay under {MAX_SKILL_MD:,}")
        try:
            meta = front_matter(text)
        except BuildError as error:
            problems.append(str(error))
            meta = {}
        skill_name, description = meta.get("name", ""), meta.get("description", "")
        if not (1 <= len(skill_name) <= MAX_NAME and NAME_RE.match(skill_name)):
            problems.append(f"name {skill_name!r} must be 1-{MAX_NAME} lowercase letters, digits and single hyphens")
        if skill_name != name:
            problems.append(f"name {skill_name!r} must match the folder name {name!r}")
        if not 1 <= len(description) <= MAX_DESCRIPTION:
            problems.append(f"description has {len(description)} characters; it must be 1-{MAX_DESCRIPTION}")
        for reference in sorted(set(REFERENCE_RE.findall(text))):
            if reference not in files:
                problems.append(f"SKILL.md mentions {reference}, which isn't in the package")

    companions = len(files) - (1 if "SKILL.md" in files else 0)
    if companions > MAX_COMPANION_FILES:
        problems.append(f"{companions} files besides SKILL.md; Cowork accepts at most {MAX_COMPANION_FILES}")
    uncompressed = sum(len(data) for data in files.values())
    if uncompressed > MAX_UNCOMPRESSED_BYTES:
        problems.append(f"package is {uncompressed:,} bytes uncompressed; the limit is {MAX_UNCOMPRESSED_BYTES:,}")
    entries = sorted(files.items())
    if not problems and len(to_zip(entries)) > MAX_ZIP_BYTES:
        problems.append(f"ZIP is larger than {MAX_ZIP_BYTES:,} bytes")
    return entries, problems


def to_zip(entries):
    """Write a reproducible ZIP: sorted entries, fixed timestamps and permissions."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for arcname, data in entries:
            info = zipfile.ZipInfo(arcname, date_time=ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compresslevel=9)
    return buffer.getvalue()


def read_zip(path):
    with zipfile.ZipFile(path) as archive:
        return sorted((name, archive.read(name)) for name in archive.namelist())


def skill_names():
    return sorted(d for d in os.listdir(SKILLS_DIR)
                  if not _ignored(d) and os.path.isdir(os.path.join(SKILLS_DIR, d)))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Build the Cowork skill ZIPs into dist/.")
    parser.add_argument("skills", nargs="*", help="skill folder names (default: all)")
    parser.add_argument("--check", action="store_true",
                        help="don't write; fail if a skill breaks a rule or its ZIP in dist/ is out of date")
    args = parser.parse_args(argv)

    available = skill_names()
    unknown = [s for s in args.skills if s not in available]
    if unknown:
        parser.error(f"unknown skill(s): {', '.join(unknown)}; available: {', '.join(available)}")

    failed = False
    for name in args.skills or available:
        entries, problems = collect(os.path.join(SKILLS_DIR, name))
        zip_path = os.path.join(DIST_DIR, name + ".zip")
        shown = os.path.relpath(zip_path, ROOT)
        if problems:
            failed = True
            print(f"{name}: FAILED")
            for problem in problems:
                print(f"  - {problem}")
            continue
        if args.check:
            if not os.path.isfile(zip_path):
                failed = True
                print(f"{name}: {shown} is missing; run python3 tools/build_skill.py")
            elif read_zip(zip_path) != entries:
                failed = True
                print(f"{name}: {shown} is out of date; run python3 tools/build_skill.py")
            else:
                print(f"{name}: OK ({len(entries)} files, {shown} is up to date)")
            continue
        os.makedirs(DIST_DIR, exist_ok=True)
        with open(zip_path, "wb") as handle:
            handle.write(to_zip(entries))
        print(f"{name}: built {shown} ({len(entries)} files)")
        for arcname, data in entries:
            print(f"  {arcname} ({len(data):,} bytes)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
