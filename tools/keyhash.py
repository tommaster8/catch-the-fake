"""keyhash.py FILE -> prints the SHA-256 of the file's bytes (the faker's commitment)."""
import hashlib
import sys
from pathlib import Path


def keyhash(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python tools/keyhash.py FILE")
    print(keyhash(sys.argv[1]))
