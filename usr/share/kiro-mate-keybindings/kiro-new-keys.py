#!/usr/bin/env python3
"""Add Kiro keys that are new since the last login to a user's own MATE key list and key sheet."""
# The desktop copies the whole custom-key list into the user's dconf the first time a shortcut is changed; from then
# on that copy hides every key the package adds later. ~/.config/mate/keybindings.txt comes from skel and goes stale
# the same way. Runs at each MATE login from /etc/xdg/autostart. Shared by the kiro-<desktop>-keybindings packages.
import ast
import re
import subprocess
from pathlib import Path

SHARE = Path("/usr/share/kiro-mate-keybindings")
LIST_KEY = None
ENTRY = "{}"
STATE = Path.home() / ".local/state/kiro-mate-keybindings/seen"
SHEET = Path.home() / ".config/mate/keybindings.txt"


def _kiro_keys():
    """(id, section header, sheet line) in package order, from keys.list."""
    rows = (SHARE / "keys.list").read_text(encoding="utf-8").splitlines()
    return [tuple(r.split("\t", 2)) for r in rows if r.count("\t") >= 2]


def _number(kid):
    m = re.search(r"kiro-(\d+)", kid)
    return int(m.group(1)) if m else 0


def _add_to_sheet(keys):
    """Put the sheet lines that are missing at the end of their section in the user's key sheet."""
    if not SHEET.exists():
        return
    text = SHEET.read_text(encoding="utf-8").splitlines()
    changed = False
    for _, header, line in keys:
        if line.strip() in {t.strip() for t in text}:
            continue
        start = next((i for i, t in enumerate(text) if t.startswith(header + " ")), None)
        if start is None:
            continue
        at = next((i for i in range(start + 1, len(text)) if text[i].startswith("── ")), len(text))
        while at > start + 1 and not text[at - 1].strip():
            at -= 1
        text.insert(at, line)
        changed = True
    if changed:
        SHEET.write_text("\n".join(text) + "\n", encoding="utf-8")


def _read_list():
    out = subprocess.run(["dconf", "read", LIST_KEY], capture_output=True, text=True, check=False).stdout.strip()
    # an empty array reads back as "@as []"
    return ast.literal_eval(out.removeprefix("@as ")) if out else []


def main():
    """Merge new Kiro keys into the user's list and sheet, remembering which keys were already offered."""
    keys = _kiro_keys()
    ids = [k for k, _, _ in keys]
    first_run = not STATE.exists()
    added = []
    if LIST_KEY:
        current = _read_list()
        present = {k for k in ids if ENTRY.format(k) in current}
        if first_run:
            # keys up to the highest Kiro number the user has were offered before; a missing one was removed on purpose
            top = max((_number(k) for k in present), default=0)
            seen = present | {k for k in ids if _number(k) <= top}
        else:
            seen = set(STATE.read_text(encoding="utf-8").split())
        added = [k for k in ids if k not in seen and k not in present]
        if added:
            subprocess.run(["dconf", "write", LIST_KEY, str(current + [ENTRY.format(k) for k in added])], check=True)
        sheet_ids = set(added) | (present if first_run else set())
    else:
        # every key is its own dconf folder and the desktop lists them itself: only the sheet can miss keys
        seen = set() if first_run else set(STATE.read_text(encoding="utf-8").split())
        sheet_ids = {k for k in ids if k not in seen}
    _add_to_sheet([k for k in keys if k[0] in sheet_ids])
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text("\n".join(sorted(seen | set(ids))) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
