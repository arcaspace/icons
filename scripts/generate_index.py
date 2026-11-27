#!/usr/bin/env python3
import datetime
import json
import pathlib

root = pathlib.Path(__file__).resolve().parent.parent
icons_dir = root / "icons"
aliases_path = root / "aliases.json"

domains = sorted(
    p.stem.lower()
    for p in icons_dir.glob("*.png")
    if p.is_file() and p.stem
)

aliases = {}
if aliases_path.exists():
    raw = json.loads(aliases_path.read_text(encoding="utf-8"))
    if isinstance(raw, dict):
        aliases = {
            str(k).strip().lower(): str(v).strip().lower()
            for k, v in raw.items()
            if str(k).strip() and str(v).strip()
        }

payload = {
    "version": 1,
    "updated_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "domains": domains,
    "aliases": dict(sorted(aliases.items())),
}

(root / "index.json").write_text(
    json.dumps(payload, ensure_ascii=False, separators=(",", ":")) + "\n",
    encoding="utf-8",
)
print(f"Generated index.json: {len(domains)} domains, {len(aliases)} aliases")
