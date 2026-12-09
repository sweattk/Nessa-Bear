#!/usr/bin/env python3
"""PreToolUse hook (Bash|PowerShell + MCP start_process|interact_with_process):
the Higgsfield execution gate. Reads `command` (shells, start_process) or `input`
(interact_with_process, e.g. a command typed into an already-open shell or REPL).

1. Any spending `higgsfield` / `higgs` / `npx @higgsfield/cli` command must name its
   prompt file:  --prompt "$(cat projects/<p>/shots/<id>_v<N>.txt)"   (video)
             or  --prompt "$(cat projects/<p>/assets/<name>.txt)"     (image asset)
   - shots file: shot_log.md must hold a row for <id> + v<N> with Auditor = PASS,
     else DENY. If PASS -> ASK (credit confirmation).
   - assets file: ASK (credit confirmation).
   - neither: DENY (the gate cannot verify what is being rendered).
2. Shell writes into projects/*/shots|assets/*.txt are DENIED so every prompt file
   goes through Write/Edit and therefore through validate_studio.py.
Read-only CLI calls (auth, --help, --version, list/status/get) pass untouched.

3. Higgsfield MCP connector tools (tool name contains "higgsfield"): read-only tools
   (balance, models_*, list_*, get_*, show_*, *status*, workspace_select) pass. Any
   other tool spends: one of its text arguments must be identical (whitespace-normalised)
   to a saved prompt file. A shots file needs Auditor = PASS for that version, then ASK;
   an assets file -> ASK; a call with no text prompt (e.g. an upload) -> ASK; a prompt
   that matches no saved file -> DENY.
"""
import glob
import json
import os
import re
import sys

CLI_RE = re.compile(r"(?:^|[\s;&|(`'\"])(?:npx\s+(?:-y\s+)?@higgsfield/cli|higgsfield|higgs)(?:\.exe|\.cmd|\.js)?(?=\s|$)", re.I)
READ_ONLY_RE = re.compile(r"(?:--help|-h\b|--version|\bhelp\b|\bauth\b|\blogin\b|\blogout\b|\bwhoami\b|\bbalance\b|\bmodels?\b|\blist\b|\bstatus\b|\bget\b)", re.I)
SPEND_RE = re.compile(r"\b(?:create|submit|render|upscale|upload)\b", re.I)
GENERATE_RE = re.compile(r"\bgenerate\b", re.I)
SHOT_FILE_RE = re.compile(r"projects[/\\]([^/\\\s\"']+)[/\\]shots[/\\]([A-Za-z0-9]+)_v(\d+)\.txt", re.I)
ASSET_FILE_RE = re.compile(r"projects[/\\]([^/\\\s\"']+)[/\\]assets[/\\][^/\\\s\"']+\.txt", re.I)
SHELL_WRITE_RE = re.compile(
    r"(?:>>?|\btee\b|Set-Content|Add-Content|Out-File)\s*(?:-\w+\s+)*[\"']?[^|;&\"']*projects[/\\][^/\\]+[/\\](?:shots|assets)[/\\][^\s\"'|;&]+\.txt",
    re.I)


def emit(decision, reason):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason}}))
    return 0


def log_has_pass(root, project, shot_id, version):
    path = os.path.join(root, "projects", project, "shot_log.md")
    try:
        with open(path, "r", encoding="utf-8") as fh:
            lines = fh.read().splitlines()
    except OSError:
        return False, "projects/%s/shot_log.md not found" % project
    header = None
    for line in lines:
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip().strip("`").strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if set(line.replace("|", "").strip()) <= set("-: "):
            continue
        row = dict(zip(header, cells))
        ver = row.get("version", "").lower().lstrip("v")
        if row.get("shot id", "").upper() == shot_id.upper() and ver == str(int(version)):
            if row.get("auditor", "").upper() == "PASS":
                return True, ""
            return False, "shot_log.md row %s v%s has Auditor='%s', not PASS" % (shot_id, version, row.get("auditor", ""))
    return False, "no shot_log.md row for %s v%s" % (shot_id, version)


MCP_READ_ONLY_RE = re.compile(
    r"^(?:balance|models?_\w+|list_\w+|get_\w+|show_\w+|\w*status\w*|workspace_select|whoami)$", re.I)


def strings_in(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for v in value.values():
            yield from strings_in(v)
    elif isinstance(value, list):
        for v in value:
            yield from strings_in(v)


def squash(text):
    return " ".join(text.split())


def match_prompt_file(root, texts):
    """(kind, project, shot_id, version) of the saved prompt file whose text equals one
    of `texts` ('shot' or 'asset'), or None."""
    wanted = {squash(t) for t in texts if len(t.strip()) >= 20}
    if not wanted:
        return None
    for path in glob.glob(os.path.join(root, "projects", "*", "shots", "*.txt")) + \
            glob.glob(os.path.join(root, "projects", "*", "assets", "*.txt")):
        try:
            with open(path, "r", encoding="utf-8") as fh:
                body = squash(fh.read())
        except OSError:
            continue
        if body and body in wanted:
            rel = os.path.relpath(path, root).replace("\\", "/")
            m = SHOT_FILE_RE.search(rel)
            if m:
                return ("shot",) + m.groups()
            return ("asset", rel, "", "")
    return None


def gate_mcp(tool, ti, root):
    short = tool.rsplit("__", 1)[-1]
    if MCP_READ_ONLY_RE.match(short):
        return 0
    texts = [s for s in strings_in(ti) if len(s.strip()) >= 20 and not s.strip().startswith(("http", "/", "data:"))]
    if not texts:
        return emit("ask", "Higgsfield call '%s' may spend credits. Confirm before it runs." % short)
    hit = match_prompt_file(root, texts)
    if hit is None:
        return emit("deny", "Higgsfield gate: the prompt in '%s' does not match any saved "
                            "projects/<p>/shots/*.txt or assets/*.txt file. Save it with Write/Edit, "
                            "audit it, log it, then send the file's exact text." % short)
    kind, project, shot_id, version = hit
    if kind == "shot":
        ok, why = log_has_pass(root, project, shot_id, version)
        if not ok:
            return emit("deny", "Higgsfield gate: %s. Run shot-auditor, log Auditor=PASS for this exact "
                                "version, then retry." % why)
        return emit("ask", "Confirm Higgsfield credit spend for shot %s v%s." % (shot_id, version))
    return emit("ask", "Confirm Higgsfield credit spend for asset prompt %s." % project)


def main():
    raw = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    data = json.loads(raw) if raw.strip() else {}
    ti = data.get("tool_input", {}) or {}
    tool = data.get("tool_name", "") or ""
    if tool.startswith("mcp__") and "higgsfield" in tool.lower():
        root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
        return gate_mcp(tool, ti, root)
    # Bash / PowerShell / DC start_process send `command`; DC interact_with_process sends `input`.
    cmd = "\n".join(str(ti[k]) for k in ("command", "input") if ti.get(k))
    root = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()

    if SHELL_WRITE_RE.search(cmd):
        return emit("deny", "Prompt files in projects/*/shots|assets must be written with the Write/Edit tools "
                            "so validate_studio.py can check them. Shell redirection into them is blocked.")

    if not CLI_RE.search(cmd):
        return 0
    # `generate create ...` spends; `generate list|status|get`, `auth`, `--help` do not.
    spends = bool(SPEND_RE.search(cmd)) or (bool(GENERATE_RE.search(cmd)) and not READ_ONLY_RE.search(cmd))
    if not spends:
        return 0

    shots = SHOT_FILE_RE.findall(cmd)
    if shots:
        for project, shot_id, version in shots:
            ok, why = log_has_pass(root, project, shot_id, version)
            if not ok:
                return emit("deny", "Higgsfield gate: %s. Run shot-auditor, log Auditor=PASS for this exact "
                                    "version, then retry." % why)
        return emit("ask", "Confirm Higgsfield credit spend before executing render.")
    if ASSET_FILE_RE.search(cmd):
        return emit("ask", "Confirm Higgsfield credit spend before executing render.")
    return emit("deny", "Higgsfield gate: pass the prompt from its saved file, e.g. "
                        "--prompt \"$(cat projects/<p>/shots/<id>_v<N>.txt)\", so the auditor PASS can be verified.")


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:  # fail closed
        emit("deny", "gate_higgsfield.py internal error (denying to be safe): %r" % (exc,))
        sys.exit(0)
