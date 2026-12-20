"""Build or verify the fixed, offline data-v1 projection. Python 3.11+, stdlib only."""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
import tempfile
import zipfile

TAG = "data-v1"
DEMO = 990001
DEMO_SYNC = "5d19c6e2f339b6b36d2305f35542faa9c394959f9244ab083be6fe56b2328b0f"
FACTS = "b0b9f2425d63941ed8685b84d24fd2f8b07749511cdc05bdffac7cea4666b7c7"
# Pins commit to the entire original ZIP, including the ZIP envelope.
PINS = {
    "base": "d74a2fed3571ed542d862d2adbf795687466d572e9137bd8e22027572591ffb3",
    "images": "4577edcfc1a8c5b6c227180cdc4b8b471af359d42d2dd815ba61f2af7042b33b",
    "index": "66ad411bd8cc81646813f989c7e71b5a2b79811f7be8c6af342975e674eee120",
}
DEMO_PATHS = {"base": "catalog/990001.json", "images": "images/DEMO_EX_001.webp",
              "index": "indexes/990001.wsi"}
DEMO_SERIES = dict(id=DEMO, count=1, hash="6d3feb6587d637f5067154650ecb93dfa348ca91842bd4ab061cff155d9b77cb",
                   code="DEMO", name="星をたどる旅", zh="循星之旅", tw="")
CARD = re.compile(r"[A-Za-z0-9]{1,5}/[A-Za-z0-9]+-[A-Za-z0-9@+_]+")
EMPTY = {177, 178, 179}


def check(ok, message):
    if not ok:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()


def read(path, limit):
    check(not path.is_symlink() and path.is_file() and 0 < path.stat().st_size <= limit,
          "Missing, linked or oversized input: " + path.name)
    return path.read_bytes()


def validate(facts):
    check(len(facts) == 170 and not (set(facts) & (EMPTY | {DEMO})), "Unexpected series set")
    for sid, values in facts.items():
        ids = [row[0] for row in values]
        for _, rare, category, color, *stats in values:
            check(re.fullmatch(r"[A-Za-z@+-]{1,6}", rare), "Invalid rarity")
            check(category in ("キャラ", "イベント", "クライマックス", ""), "Invalid type")
            check(color in ("red", "yellow", "blue", "green", "purple", "-"), "Invalid color")
            check(len(stats) == 4 and all(type(n) is int and 0 <= n <= 99999 for n in stats), "Invalid stat")
        check(type(sid) is int and abs(sid) < 10**8, "Invalid series ID")
        check(0 < len(ids) <= 12000 and ids == sorted(set(ids)), "Duplicate/unsorted/invalid card count")
        for key in ids:
            check(isinstance(key, str) and len(key) <= 120 and
                  (CARD.fullmatch(key) or (sid == 88 and key == "IMS/SE55-02 SP")), "Unexpected card number")
    check(sha(encode(sorted(facts.items()))) == FACTS, "Not the reviewed data-v1 facts; do not auto-approve changes")


def fields(c):
    return (c["id"], c["rare"], "" if c["type"] == "1" else c["type"], c["color"],
            c["level"], c["cost"], c["power"], c["soul"])


def project(root):
    # Only numeric series keys, card numbers and game stats can pass through from the source.
    facts, seen, empty = {}, set(), set()
    for s in json.loads(read(root / "catalog.json", 4000000)):
        sid = s["id"]
        check(type(sid) is int and abs(sid) < 10**8 and sid not in seen, "Invalid/duplicate series")
        seen.add(sid)
        rows = json.loads(read(root / "catalog" / f"{sid}.json", 32000000))
        check(isinstance(rows, list) and len(rows) == s["count"], "Stale source counts")
        if rows:
            facts[sid] = sorted(fields(c) for c in rows)
        else:
            empty.add(sid)
    check(empty == EMPTY, "Unexpected empty series")
    validate(facts)
    return facts


def catalog_zip(sid, ids):
    raw = encode([dict(id=k, title=k, jp="", img="", factsOnly=True, rare=rare, type=category,
                       color=color, level=level, cost=cost, power=power, soul=soul)
                  for k, rare, category, color, level, cost, power, soul in ids])
    check(len(raw) <= 32000000, "Oversized catalog")
    buffer = BytesIO()
    # Fixed timestamp, OS, permissions and STORE mode: no paths, zlib or clock dependency.
    info = zipfile.ZipInfo(f"catalog/{sid}.json", (1980, 1, 1, 0, 0, 0))
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    with zipfile.ZipFile(buffer, "w") as z:
        z.writestr(info, raw)
    return raw, buffer.getvalue()


def member(blob, name):
    with zipfile.ZipFile(BytesIO(blob)) as z:
        check(not z.comment and z.namelist() == [name], "Unexpected ZIP member or comment")
        info = z.infolist()[0]
        check(not info.comment and not info.extra and info.orig_filename == name and
              0 < info.file_size <= 32000000, "Bad ZIP metadata")
        return z.read(info)  # validates CRC


def assemble(facts, demo_dir):
    validate(facts)
    series, packs, result = [], [], {}

    def add(s, kind, blob, raw):
        sid = s["id"]
        digest = sha(blob)
        name = str(sid) + ("" if kind == "base" else "-" + kind) + ".zip"
        p = dict(sid=sid, kind=kind, name=name, url="packs/" + name, bytes=len(blob),
                 sha256=digest, count=s["count"], images=int(kind == "images"),
                 refs=int(kind == "index"), asset=digest + ".zip", tag=TAG)
        if kind == "index":
            check(raw[:8] == b"WSI2\x00\x00\x00\x01", "Bad original index")
            p["indexSha256"] = sha(raw)
        elif kind == "images":
            check(raw[:4] == b"RIFF" and raw[8:12] == b"WEBP", "Bad original image")
        else:
            check(sha(raw) == s["hash"], "Bad catalog SHA-256")
        result[p["asset"]] = blob
        packs.append(p)

    for sid, ids in sorted(facts.items()):
        raw, blob = catalog_zip(sid, ids)
        code = "/".join(sorted({k[0].partition("/")[0] for k in ids}))
        check(0 < len(code) <= 256, "Bad prefix list")
        s = dict(id=sid, count=len(ids), hash=sha(raw), code=code, name="", zh="", tw="", factsOnly=True)
        series.append(s)
        add(s, "base", blob, raw)
    series.insert(0, DEMO_SERIES)
    for kind, digest in PINS.items():
        blob = read(demo_dir / (digest + ".zip"), 1000000)
        check(sha(blob) == digest, "Changed original demo ZIP")
        add(DEMO_SERIES, kind, blob, member(blob, DEMO_PATHS[kind]))
    packs.sort(key=lambda p: p["name"])
    result["sync.json"] = encode(dict(version=1, series=series, packs=packs))
    check(len(result) == len(packs) + 1 <= 1000 and len(result["sync.json"]) <= 4000000, "Release limits")
    return result


def verify(root):
    # Reconstruct from only the release's facts and three pinned demo assets. Reject all
    # differences, including extra fields, ZIP comments, unlisted files or hidden bytes.
    manifest = read(root / "sync.json", 4000000)
    sync = json.loads(manifest)
    check(len(sync["packs"]) == 173 and len(sync["series"]) == 171, "Wrong number of shards")
    facts = {}
    for p in sync["packs"]:
        sid = p["sid"]
        check(type(sid) is int and abs(sid) < 10**8, "Bad ID")
        check(re.fullmatch("[0-9a-f]{64}", p["sha256"]) and p["asset"] == p["sha256"] + ".zip",
              "Bad asset name")
        blob = read(root / p["asset"], 32001000)
        check(sha(blob) == p["sha256"] and len(blob) == p["bytes"] and p["tag"] == TAG, "Bad asset")
        if sid == DEMO:
            continue
        check(p["kind"] == "base" and sid not in facts, "Unexpected third-party shard")
        rows = json.loads(member(blob, f"catalog/{sid}.json"))
        facts[sid] = [fields(c) for c in rows]
    rebuilt = assemble(facts, root)
    check({f.name for f in root.iterdir()} == set(rebuilt), "Missing or extra files")
    for name, data in rebuilt.items():
        check(read(root / name, 32001000) == data, "Noncanonical contents: " + name)
    print(f"{TAG}: {len(facts)} factual series, {sum(map(len, facts.values()))} entries, "
          f"{len({row[0] for rows in facts.values() for row in rows})} distinct IDs; + 1 original demo (3 shards)")
    print(f"Verified {len(rebuilt)} files / {sum(map(len, rebuilt.values()))} bytes; sync.json SHA-256 {sha(manifest)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    build = sub.add_parser("build")
    build.add_argument("--assets", required=True, type=Path, help="Local catalog.json + catalog/ snapshot root")
    build.add_argument("--demo", required=True, type=Path, help="Original demo-v1 release directory")
    build.add_argument("--out", required=True, type=Path, help="New output directory under an existing parent")
    sub.add_parser("verify").add_argument("release", type=Path)
    args = parser.parse_args()
    if args.action == "verify":
        verify(args.release)
        return
    check(not args.out.exists() and not args.out.is_symlink(), "Output must not already exist")
    check(sha(read(args.demo / "sync.json", 4000000)) == DEMO_SYNC, "Not the original demo-v1 manifest")
    data = assemble(project(args.assets), args.demo)
    with tempfile.TemporaryDirectory(dir=args.out.parent) as tmp:
        stage = Path(tmp) / "assets"
        stage.mkdir()
        for name, blob in data.items():
            (stage / name).write_bytes(blob)
        verify(stage)
        stage.rename(args.out)


if __name__ == "__main__":
    main()
