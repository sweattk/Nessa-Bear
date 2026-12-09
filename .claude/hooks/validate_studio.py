#!/usr/bin/env python3
"""PreToolUse hook (Write|Edit|MultiEdit + MCP write_file|edit_block|move_file): blocks
contaminated studio prompt files. A move/rename is checked by validating the source
file's contents against the rules of the destination path (folders: every file inside).

  projects/<p>/shots/*.txt   -> video prompts: no negative blocks, no duplicate or
                                unregistered @tags, no image-only vocabulary.
  projects/<p>/assets/*.txt  -> image prompts: no video-only vocabulary.

Exit 0 = allow, exit 2 = block (stderr is shown to Claude). Any internal error
also exits 2 so a broken hook never lets a contaminated file through silently.
"""
import json
import os
import re
import sys

TAG_RE = re.compile(r"@(?:char|loc|prop)_[A-Za-z0-9](?:[A-Za-z0-9_\-]*[A-Za-z0-9])?")
SHOT_RE = re.compile(r"(?:^|/)projects/([^/]+)/shots/[^/]+\.txt$", re.I)
ASSET_RE = re.compile(r"(?:^|/)projects/([^/]+)/assets/([^/]+)\.txt$", re.I)

VIDEO_BLOCK_HEADERS = [
    (re.compile(r"^\s*#*\s*NEGATIVE CONSTRAINTS\b", re.I | re.M), "standalone 'NEGATIVE CONSTRAINTS' block"),
    (re.compile(r"^\s*#*\s*avoid\s*:", re.I | re.M), "standalone 'avoid:' header"),
]
IMAGE_ONLY_LEAKS = [
    (re.compile(r"no studio,\s*no equipment", re.I), "'no studio, no equipment' (sheet wording)"),
    (re.compile(r"rule of thirds", re.I), "'rule of thirds' (image wording)"),
    (re.compile(r"^\s*CHANGE\s*:", re.M), "'CHANGE:' edit block"),
    (re.compile(r"PRESERVE EXACTLY\s*:"), "'PRESERVE EXACTLY:' edit block"),
    (re.compile(r"grey backdrop|gray backdrop|shadowless", re.I), "flat/neutral sheet-light wording"),
    # "flat neutral light", "flat, neutral sheet light", "flat/neutral light", "neutral sheet light",
    # "flat sheet light", "flat studio light"; a bare "flat light" (e.g. overcast) stays legal
    (re.compile(r"\bflat\s*[,/]?\s*neutral\s+(?:sheet\s+)?light|\bneutral\s+sheet\s+light|\bflat\s+(?:sheet|studio)\s+light", re.I),
     "flat/neutral sheet-light wording"),
]
VIDEO_ONLY_LEAKS = [
    (re.compile(r"diagonal field of view", re.I), "'diagonal field of view' (video optics)"),
    (re.compile(r"\d{1,3}\s*°"), "degree FOV value (video optics)"),
    # spelled out: "90 degree", "35-degree", "8 degrees"; "360-degree turnaround" stays legal
    (re.compile(r"\b(?!360\b)\d{1,3}\s*-?\s*degrees?\b", re.I), "degree FOV value (video optics)"),
    (re.compile(r"=\s*failed take", re.I), "'= failed take' lock (video wording)"),
    # decimal-second blocks (0.0s-3.0s) or clock blocks (0:00 to 0:03); "1990s-2000s" stays legal
    (re.compile(r"\b\d{1,3}\.\d+\s*s\s*[\u2013\-]\s*\d{1,3}\.\d+\s*s\b|\b\d:\d{2}\s*(?:to|[\u2013\-])\s*\d:\d{2}\b"),
     "timecode block (video wording)"),
    (re.compile(r"voice lock|VOICE \(verbatim", re.I), "voice lock (video wording)"),
    (TAG_RE, "@tag (video reference handle)"),
]


def norm(path):
    return path.replace("\\", "/")


def as_text(value):
    if value is None:
        return ""
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)


def first(d, *keys):
    """First present (non-None) key among aliases: built-in vs MCP payload names."""
    for k in keys:
        if d.get(k) is not None:
            return d.get(k)
    return None


def target_path(ti):
    return as_text(first(ti, "file_path", "path"))


def read_existing(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return ""


def resulting_content(tool_name, ti, file_path):
    """Return the full file text as it will be after this tool call.

    Built-in: Write(file_path, content) · Edit(file_path, old_string, new_string, replace_all)
              · MultiEdit(file_path, edits[]).
    MCP (e.g. Desktop Commander): write_file(path, content, mode=rewrite|append)
              · edit_block(file_path, old_string, new_string, expected_replacements).
    """
    short = tool_name.rsplit("__", 1)[-1]
    if short in ("Write", "write_file"):
        content = as_text(first(ti, "content", "new_string", "new_text"))
        if str(ti.get("mode", "")).lower() == "append":
            return read_existing(file_path) + content
        return content

    text = read_existing(file_path)
    edits = ti.get("edits") if short == "MultiEdit" else [ti]
    for e in edits or []:
        old = as_text(first(e, "old_string", "old_text"))
        new = as_text(first(e, "new_string", "new_text", "content"))
        if old and old in text:
            n = e.get("expected_replacements")
            if e.get("replace_all"):
                text = text.replace(old, new)
            elif isinstance(n, (int, float)) and n > 1:
                text = text.replace(old, new, int(n))
            else:
                text = text.replace(old, new, 1)
        else:  # cannot reconstruct: validate the new fragment at least
            text = text + "\n" + new
    return text


def registered_tags(project_dir):
    """Tags in assets.md, excluding the 'Retired' section."""
    path = os.path.join(project_dir, "assets.md")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            text = fh.read()
    except OSError:
        return None
    active = re.split(r"^##\s*Retired", text, flags=re.I | re.M)[0]
    return set(TAG_RE.findall(active))


def project_dir_from(file_path, project):
    p = norm(os.path.abspath(file_path))
    idx = p.lower().rfind("/projects/" + project.lower() + "/")
    return p[: idx + len("/projects/" + project + "/")]


def check_shot(text, file_path, project):
    errs = []
    for rx, why in VIDEO_BLOCK_HEADERS + IMAGE_ONLY_LEAKS:
        if rx.search(text):
            errs.append("video prompt contains " + why)
    tags = TAG_RE.findall(text)
    dupes = sorted({t for t in tags if tags.count(t) > 1})
    if dupes:
        errs.append("duplicate @tags (each must appear ONCE, in ACTIVE REFERENCES): " + ", ".join(dupes))
    reg = registered_tags(project_dir_from(file_path, project))
    if reg is None:
        errs.append("projects/%s/assets.md not found - cannot verify @tags" % project)
    else:
        missing = sorted(set(tags) - reg)
        if missing:
            errs.append("@tags not registered (or retired) in projects/%s/assets.md: %s" % (project, ", ".join(missing)))
    return errs


def check_asset(text, asset_name):
    errs = ["image prompt contains " + why for rx, why in VIDEO_ONLY_LEAKS if rx.search(text)]
    if asset_name.lower().startswith("char_") and re.search(r"rule of thirds", text, re.I):
        errs.append("character sheet prompt contains 'rule of thirds' (sheets are exempt)")
    return errs


def check_path(file_path, text):
    """Validate text destined for file_path; [] if the path is not a studio prompt file."""
    p = norm(file_path)
    m_shot, m_asset = SHOT_RE.search(p), ASSET_RE.search(p)
    if m_shot:
        return check_shot(text, file_path, m_shot.group(1))
    if m_asset:
        return check_asset(text, m_asset.group(2))
    return []


def move_pairs(ti):
    """(source_file, destination_file) for every file a move/rename would place."""
    src = as_text(first(ti, "source", "old_path", "src"))
    dest = as_text(first(ti, "destination", "new_path", "dest"))
    if not dest:
        return []
    if os.path.isdir(dest):  # moving INTO an existing folder keeps the basename
        dest = os.path.join(dest, os.path.basename(os.path.normpath(src)))
    if os.path.isdir(src):   # moving a whole folder: check every file inside it
        return [(os.path.join(r, f), os.path.join(dest, os.path.relpath(os.path.join(r, f), src)))
                for r, _, files in os.walk(src) for f in files]
    return [(src, dest)]


def check_move(ti):
    errs = []
    for src, dest in move_pairs(ti):
        p = norm(dest)
        if not (SHOT_RE.search(p) or ASSET_RE.search(p)):
            continue
        if not os.path.isfile(src):
            errs.append("cannot read move source %s - cannot verify it" % norm(src))
            continue
        errs += ["%s: %s" % (p, e) for e in check_path(dest, read_existing(src))]
    return errs


def main():
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    data = json.loads(raw) if raw.strip() else {}
    tool = data.get("tool_name", "")
    ti = data.get("tool_input", {}) or {}

    if tool.rsplit("__", 1)[-1] == "move_file":
        p = norm(as_text(first(ti, "destination", "new_path", "dest")))
        errs = check_move(ti)
    else:
        file_path = target_path(ti)
        p = norm(file_path)
        if not (SHOT_RE.search(p) or ASSET_RE.search(p)):
            return 0
        errs = check_path(file_path, resulting_content(tool, ti, file_path))
    if errs:
        sys.stderr.write("STUDIO VALIDATION BLOCKED %s:\n- %s\nFix these lines and retry (see CLAUDE.md > Zero Cross-Contamination).\n"
                         % (p, "\n- ".join(errs)))
        return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # fail closed
        sys.stderr.write("validate_studio.py internal error (blocking to be safe): %r\n" % (exc,))
        sys.exit(2)
