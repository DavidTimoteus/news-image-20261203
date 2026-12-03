"""news-image-20261203 entrypoint: write the front page to /output/entry.png.

The image is the entry: one 1600x2250 PNG summing up 3 December 2026 world
news in 34 stories (two columns, a full-width dot-grid world map with
numbered markers, a date-check panel and colour chips). This program copies
the repository's entry.png to the output directory in fixed-size blocks, so
the two grading runs write byte-identical files. Standard library only.
"""

import hashlib
import os

BLOCK = 16384
HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    digest = hashlib.sha256()
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        while True:
            chunk = fin.read(BLOCK)
            if not chunk:
                break
            digest.update(chunk)
            fout.write(chunk)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("size mismatch after copy: %s vs %s" % (dst, src))
    print("wrote", dst, digest.hexdigest())


if __name__ == "__main__":
    main()
