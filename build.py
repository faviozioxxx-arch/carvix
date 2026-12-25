#!/usr/bin/env python3
"""Builds a Carvix metadata/resource repack from the supplied original JAR.

Important: this does NOT decompile or port Minecraft bytecode. It updates Fabric
metadata and the in-client logo only. Minecraft 1.21.11 compatibility is not
guaranteed until the mixins and API calls are rebuilt/tested against 1.21.11.
"""
from pathlib import Path
import json, zipfile, tempfile, os

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "input" / "carvix-original-1.21.4.jar"
OUTPUT = ROOT / "build" / "libs" / "carvix-1.21.11-experimental.jar"

def main():
    if not SOURCE.is_file():
        raise SystemExit(f"Missing input JAR: {SOURCE}")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(SOURCE, "r") as src:
        entries = [(i, src.read(i.filename)) for i in src.infolist() if not i.is_dir()]
    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as out:
        for info, data in entries:
            name = info.filename
            if name == "fabric.mod.json":
                meta = json.loads(data.decode("utf-8"))
                meta["id"] = "carvix"
                meta["name"] = "Carvix"
                meta["version"] = "1.1.11-experimental"
                meta.setdefault("depends", {})["minecraft"] = "=1.21.11"
                meta.setdefault("depends", {})["java"] = ">=21"
                meta["description"] = (
                    "Carvix experimental repack. Original 1.21.4 bytecode retained; "
                    "1.21.11 runtime compatibility is unverified."
                )
                data = (json.dumps(meta, ensure_ascii=False, indent=2) + "\n").encode()
            elif name == "assets/systemdlc/icons/logo.json":
                data = json.dumps({
                    "name":"logo","width":22,"height":22,"strokeWidth":1.8,
                    "filled":False,
                    "paths":["M17.8 5.2C16.1 3.8 14.1 3 11.8 3C6.9 3 3 6.9 3 11.8C3 16.7 6.9 20.6 11.8 20.6C14.1 20.6 16.1 19.8 17.8 18.4"]
                }, separators=(",", ":")).encode()
            # Preserve the ZIP entry metadata as far as zipfile permits.
            out.writestr(info, data)
    print(f"Built: {OUTPUT}")
    print("NOTE: metadata/resource repack only; not a verified 1.21.11 source port.")

if __name__ == "__main__":
    main()
