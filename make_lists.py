"""Put your own files in data/samp, data/full, data/lite, then run: python make_lists.py"""
import json
from pathlib import Path
from urllib.parse import quote

BASE = "https://raw.githubusercontent.com/anaserree/Darbaanas/main"
ROOT = Path(__file__).resolve().parent

for kind in ("samp", "full", "lite"):
    folder = ROOT / "data" / kind
    files = []
    for f in sorted(folder.rglob("*")):
        if not f.is_file() or f.name.startswith("."):
            continue
        rel = f.relative_to(folder).as_posix()
        files.append({
            "name": f.name,
            "size": str(f.stat().st_size),
            "path": rel,
            "url": f"{BASE}/data/{kind}/{quote(rel)}",
            "gpu": "all",
        })
    out = ROOT / f"{kind}_list.json"
    out.write_text(json.dumps({"files": files}, indent=2), encoding="utf-8")
    print(out.name, len(files), "files")
