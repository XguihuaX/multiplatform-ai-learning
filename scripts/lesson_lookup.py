"""Literal search and line readback over the local catalog. No model or network."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read_note(record):
    path = (ROOT / record["note_path"]).resolve()
    path.relative_to((ROOT / "knowledge").resolve())
    return path.read_text(encoding="utf-8").splitlines()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="keyword or catalog ID")
    parser.add_argument("--lines", nargs=2, type=int, metavar=("FIRST", "LAST"))
    parser.add_argument("--limit", type=int, default=8)
    args = parser.parse_args()
    records = json.loads((ROOT / "sources/catalog.json").read_text(encoding="utf-8"))
    key = args.query.strip().casefold()
    if not key or args.limit < 1:
        parser.error("Use a nonempty query and positive limit")
    if args.lines:
        record = next((r for r in records if key == r["id"].casefold()), None)
        if not record:
            parser.error("Unknown catalog ID")
        lines = read_note(record)
        start, stop = args.lines
        if not 1 <= start <= stop <= len(lines):
            parser.error(f"Expected 1 <= FIRST <= LAST <= {len(lines)}")
        print(record["note_path"], record["url"])
        for number in range(start, stop + 1):
            print(number, lines[number - 1])
        return
    count = 0
    for record in records:
        for number, line in enumerate(read_note(record), 1):
            pos = line.casefold().find(key)
            if pos >= 0:
                left = max(0, pos - 50)
                print(f"{record['id']} L{number} {line[left:pos+len(key)+110]}")
                count += 1
                if count >= args.limit:
                    return
                break
    if count == 0:
        print("No literal match")


if __name__ == "__main__":
    main()
