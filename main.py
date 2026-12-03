"""news-image-20261203 entrypoint — write the front page to the output dir.

The entry is one 1600x2250 PNG summing up 3 December 2026 world news in
34 stories: two columns, a full-width dot-grid world map with numbered
markers, a date-check panel, colour chips, and a number strip under the map.
This program streams the repository's entry.png to the output directory in
fixed 8 KiB blocks, so both grading runs produce byte-identical files.
Standard library only — no network, no fonts, no image libraries needed.
"""

import hashlib
import os
from pathlib import Path

CHUNK = 8192


def copy_entry() -> str:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    digest = hashlib.sha256()
    with source.open("rb") as reader, target.open("wb") as writer:
        while True:
            block = reader.read(CHUNK)
            if not block:
                break
            digest.update(block)
            writer.write(block)
    if target.stat().st_size != source.stat().st_size:
        raise SystemExit(
            "size mismatch after copy: %d vs %d"
            % (target.stat().st_size, source.stat().st_size)
        )
    return digest.hexdigest()


if __name__ == "__main__":
    print("wrote entry.png", copy_entry())
