#!/usr/bin/env python3
"""Materialize preserved donor archives; never run donor code or install packages."""
import argparse, hashlib, json, pathlib, shutil, stat, subprocess, zipfile
ROOT = pathlib.Path(__file__).resolve().parent
MANIFEST = json.loads((ROOT / "manifest.json").read_text())
OUT = ROOT / "materialized"
def git_hash(p):
    h = hashlib.sha1(("blob %d\0" % p.stat().st_size).encode())
    with p.open("rb") as f:
        for block in iter(lambda:f.read(1024*1024), b""): h.update(block)
    return h.hexdigest()
def extract_safely(path, dest):
    if dest.exists(): raise RuntimeError(f"Refusing to overwrite {dest}; remove it explicitly to re-extract")
    with zipfile.ZipFile(path) as z:
        if z.testzip(): raise RuntimeError(f"Bad zip: {path}")
        for info in z.infolist():
            target = (dest / info.filename).resolve()
            if not target.is_relative_to(dest.resolve()) or stat.S_ISLNK(info.external_attr >> 16):
                raise RuntimeError(f"Unsafe archive member: {info.filename}")
        dest.mkdir(parents=True)
        z.extractall(dest)
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--upstream", action="store_true", help="Also clone pinned full upstream source trees; requires network")
    parser.add_argument("--only", action="append", default=[], help="Exact archive name; repeat as needed")
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    packed = OUT / "_reassembled"; packed.mkdir(exist_ok=True)
    known = {a["name"] for a in MANIFEST["archives"]}
    if set(args.only) - known: raise SystemExit(f"Unknown archive name(s): {set(args.only)-known}")
    for a in MANIFEST["archives"]:
        name = a["name"]
        if args.only and name not in args.only: continue
        if a["parts"]:
            path = packed / name
            parts = ROOT / "parts" / name
            expected = [parts / ("part-%03d" % i) for i in range(a["parts"])]
            if any(not p.is_file() for p in expected): raise RuntimeError(f"Missing part for {name}")
            with path.open("wb") as out:
                for p in expected:
                    with p.open("rb") as src: shutil.copyfileobj(src, out)
        else: path = ROOT / "archives" / name
        got = git_hash(path)
        if got != a["git_blob_sha1"]: raise RuntimeError(f"Source bytes mismatch: {name}: {got}")
        print(f"VERIFIED ORIGINAL: {name} {got}")
        if not args.verify_only:
            dest = OUT / name.removesuffix(".zip")
            if dest.exists(): print(f"EXISTS (not overwritten): {dest}")
            else: extract_safely(path, dest); print(f"EXTRACTED {dest}")
    if args.upstream:
        for u in MANIFEST["upstream"]:
            dst=OUT / "_upstream" / u["name"]; dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.exists():
                subprocess.run(["git","clone","--filter=blob:none","--no-checkout",u["repository"],str(dst)],check=True)
                subprocess.run(["git","-C",str(dst),"checkout","--detach",u["commit"]],check=True)
            actual=subprocess.check_output(["git","-C",str(dst),"rev-parse","HEAD"],text=True).strip()
            if actual != u["commit"]: raise RuntimeError(f"Pinned source mismatch: {u['name']}: {actual}")
            print(f"PINNED SOURCE: {u['name']} {actual}")
if __name__ == "__main__": main()
