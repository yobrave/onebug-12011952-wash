import json
import os
from pathlib import Path

DRUM_LIMIT = 280

def pull_load():
    panel = Path(__file__).resolve().parent
    return (panel / "entry.txt").read_text(encoding="utf-8").strip()

def dry(load):
    tray = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    tray.mkdir(parents=True, exist_ok=True)
    (tray / "entry.txt").write_text(load + "\n", encoding="utf-8")

load = pull_load()
if not load:
    raise SystemExit("drum empty")
if len(load) > DRUM_LIMIT:
    raise SystemExit("load over limit: %d > %d" % (len(load), DRUM_LIMIT))
dry(load)
print(json.dumps({"drum": "full", "chars": len(load), "limit": DRUM_LIMIT, "cycle": "wash-r2-1202"}))
