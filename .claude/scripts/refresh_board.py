#!/usr/bin/env python3
"""Refresh a project's board.html from its files (zero dependencies).

usage: python3 .claude/scripts/refresh_board.py projects/<project_name>

Reads shot_log.md, assets.md, shots/*.txt and lists renders/ + assets/ images, then
rewrites ONLY the JSON inside <script id="board-data"> in board.html. Paths stay
relative so board.html works when opened straight from disk.
"""
import datetime
import json
import os
import re
import sys

TAG_ROW = re.compile(r"^\|\s*`?(@(?:char|loc|prop)_[A-Za-z0-9_\-]+)`?\s*\|([^|]*)\|")
DATA_BLOCK = re.compile(r'(<script id="board-data" type="application/json">)(.*?)(</script>)', re.S)
VIDEO_EXT = (".mp4", ".webm", ".mov", ".m4v")
IMAGE_EXT = (".png", ".jpg", ".jpeg", ".webp")


def read(path):
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return fh.read()
    except OSError:
        return ""


def md_table(text, first_header):
    rows, header = [], None
    for line in text.splitlines():
        t = line.strip()
        if not t.startswith("|"):
            if header:
                break
            continue
        cells = [c.strip().strip("`") for c in t.strip("|").split("|")]
        if header is None:
            if cells[0].lower() == first_header:
                header = [c.lower() for c in cells]
            continue
        if set(t.replace("|", "").strip()) <= set("-: "):
            continue
        rows.append(dict(zip(header, cells + [""] * (len(header) - len(cells)))))
    return rows


def parse_log(text):
    return [{"shot": r.get("shot id", ""), "version": r.get("version", ""), "mode": r.get("mode", ""),
             "change": r.get("single-line change", ""), "auditor": r.get("auditor", ""),
             "render": r.get("render file", ""), "verdict": r.get("verdict", "")}
            for r in md_table(text, "shot id")]


def parse_tags(text):
    active = re.split(r"^##\s*Retired", text, flags=re.I | re.M)[0]
    out, section = [], ""
    for line in active.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        m = TAG_ROW.match(line)
        if m:
            cells = [c.strip() for c in line.split("|")]
            out.append({"tag": m.group(1), "section": section, "state": m.group(2).strip(),
                        "status": cells[-2] if len(cells) > 2 else ""})
    return out


def listing(project, sub, exts):
    d = os.path.join(project, sub)
    if not os.path.isdir(d):
        return []
    return sorted("%s/%s" % (sub, n) for n in os.listdir(d) if n.lower().endswith(exts))


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    project = os.path.abspath(sys.argv[1])
    board = os.path.join(project, "board.html")
    html = read(board)
    if not DATA_BLOCK.search(html):
        sys.exit("board.html missing or has no <script id=\"board-data\"> block: %s" % board)

    prompts = {}
    shots_dir = os.path.join(project, "shots")
    if os.path.isdir(shots_dir):
        for n in sorted(os.listdir(shots_dir)):
            if n.lower().endswith(".txt"):
                prompts[n[:-4]] = read(os.path.join(shots_dir, n))

    data = {
        "project": os.path.basename(project.rstrip("/\\")),
        "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "log": parse_log(read(os.path.join(project, "shot_log.md"))),
        "prompts": prompts,
        "renders": listing(project, "renders", VIDEO_EXT),
        "images": listing(project, "assets", IMAGE_EXT),
        "tags": parse_tags(read(os.path.join(project, "assets.md"))),
    }
    payload = "\n" + json.dumps(data, ensure_ascii=False, indent=1).replace("</", "<\\/") + "\n"
    html = DATA_BLOCK.sub(lambda m: m.group(1) + payload + m.group(3), html, count=1)
    with open(board, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("board refreshed: %s (%d versions, %d renders, %d images, %d tags)"
          % (board, len(data["log"]), len(data["renders"]), len(data["images"]), len(data["tags"])))


if __name__ == "__main__":
    main()
