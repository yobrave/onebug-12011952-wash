"""Stage the washing-machine one-liner for the make.fun bounty gate."""
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
LOWER, UPPER = 1, 280


def stage_entry():
    raw = SOURCE.read_bytes().decode("utf-8")
    line = raw.replace("\r", "").strip()
    trimmed = " ".join(line.split())
    return trimmed


def emit(receipt, dest):
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "entry.txt"
    target.write_text(receipt["staged"] + "\n", newline="\n", encoding="utf-8")
    return target


def main():
    dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    try:
        staged = stage_entry()
    except FileNotFoundError:
        print(json.dumps({"ok": False, "why": "entry.txt missing next to main.py"}))
        return 1
    body = staged.replace(" ", "")
    ok = LOWER <= len(staged) <= UPPER and len(body) > 0
    if not ok:
        print(json.dumps({"ok": False, "why": "length out of gate range", "chars": len(staged)}))
        return 1
    out = emit({"staged": staged}, dest)
    print(json.dumps({"ok": True, "chars": len(staged), "wrote": str(out), "stamp": "wash-12011952"}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
