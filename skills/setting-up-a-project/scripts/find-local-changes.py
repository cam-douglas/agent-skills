"""List the files in an old control-plane copy that differ from its template, so only project content is migrated.

Usage: python3 find-local-changes.py <copy-dir> <template-dir>
"""
import hashlib
import sys
from pathlib import Path


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main(argv):
    if len(argv) != 3 or not all(Path(p).is_dir() for p in argv[1:]):
        print(__doc__.strip())
        return 2
    copy, template = Path(argv[1]), Path(argv[2])
    extra, changed, same = [], [], 0
    for path in sorted(p for p in copy.rglob("*") if p.is_file() and p.name != ".DS_Store"):
        rel = path.relative_to(copy)
        twin = template / rel
        if not twin.is_file():
            extra.append(rel)
        elif digest(twin) != digest(path):
            changed.append(rel)
        else:
            same += 1
    for label, items in (("only in the copy", extra), ("changed from the template (or the template has moved on)", changed)):
        print(f"{label}: {len(items)}")
        print("\n".join(f"  {p}" for p in items) or "  none")
    print(f"identical to the template: {same} files, safe to delete once migrated")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
