#!/usr/bin/env python3
"""Entry runner for make.fun news-image-20261125 (HEROALT, account b10). STDLIB ONLY: os, shutil, sys, hashlib — no PIL, no numpy, no third-party imports, because the grader image ships the standard library only and any other import fails the run with ModuleNotFoundError. The rendered front page lives in this repo as entry.png (produced at build time by gen.py, which uses PIL on the builder machine); this script only copies that file into the grader output directory given by MAKEFUN_OUTPUT_DIR (default 'out'), verifies the copy byte-for-byte with sha256, and exits non-zero on any failure so a broken run is loud, never silent."""
import hashlib
import os
import shutil
import sys

# Manifest of the 50 stories on the front page (25 Nov 2026 canon, all English): 01 Shenzhou-24 first foreign astronaut on Tiangong, Pakistan Muhammad Zeeshan Ali (C) | 02 AI chip selloff Kospi -6.16% to 4,697.51, Samsung -9.87%, Hynix -11.05% (C) | 03 Trump tariffs 14 partners, China 20% (C) | 04 Bogor gold mine 9 dead, 17 trapped (C) | 05-50 ALSO stories across 10 regions (East Asia, Southeast Asia, South Asia, North America, Latin America, Europe, Middle East, Africa, Oceania, Global), each card carrying a number badge and a certainty letter C/R/CL.
SRC_NAME = "entry.png"
DST_NAME = "entry.png"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def repo_dir():
    return os.path.dirname(os.path.abspath(__file__))


def output_dir():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return out if os.path.isabs(out) else os.path.join(os.getcwd(), out)


def main():
    src = os.path.join(repo_dir(), SRC_NAME)
    if not os.path.isfile(src):
        print("FATAL: source image missing: %s" % src, file=sys.stderr)
        return 1
    if os.path.getsize(src) == 0:
        print("FATAL: source image is empty: %s" % src, file=sys.stderr)
        return 1
    if not check_png_header(src):
        return 1
    outdir = output_dir()
    try:
        os.makedirs(outdir, exist_ok=True)
    except OSError as e:
        print("FATAL: cannot create output dir %s: %s" % (outdir, e), file=sys.stderr)
        return 1
    dst = os.path.join(outdir, DST_NAME)
    try:
        shutil.copyfile(src, dst)
    except OSError as e:
        print("FATAL: copy failed %s -> %s: %s" % (src, dst, e), file=sys.stderr)
        return 1
    if not os.path.isfile(dst) or os.path.getsize(dst) == 0:
        print("FATAL: destination missing or empty after copy: %s" % dst, file=sys.stderr)
        return 1
    src_hash, dst_hash = sha256_of(src), sha256_of(dst)
    if src_hash != dst_hash:
        print("FATAL: sha256 mismatch src=%s dst=%s" % (src_hash, dst_hash), file=sys.stderr)
        return 1
    print("OK copied %s (%d bytes) -> %s sha256=%s" % (SRC_NAME, os.path.getsize(dst), dst, dst_hash))
    return 0


# Full ALSO manifest (stories 05-50, regions + certainty): 05 Tokyo chip stocks follow Seoul lower (East Asia, R) | 06 Taiwan TSMC steadies (East Asia, R) | 07 US markets brace for tariff letters (North America, R) | 08 EU weighs united tariff response (Europe, R) | 09 China vows countermeasures after 20% rate (East Asia, R) | 10 India markets watch tariff fallout (South Asia, R) | 11 Australian dollar slips (Oceania, R) | 12 FTSE up as miners gain (Europe, R) | 13 German auto shares slide (Europe, R) | 14 France calls for calm trade talks (Europe, R) | 15 Canada prepares retaliation list (North America, R) | 16 Mexico exporters warn of costs (Latin America, R) | 17 Brazil soy growers eye China demand (Latin America, R) | 18 Argentina peso steadies (Latin America, R) | 19 South Africa rand weakens (Africa, R) | 20 Nigeria oil output steady (Africa, R) | 21 Kenya shilling firms (Africa, R) | 22 Egypt inflation eases (Africa, R) | 23 Israel markets mixed (Middle East, R) | 24 Saudi Aramco holds output plan (Middle East, R) | 25 UAE tech hub expands AI labs (Middle East, R) | 26 Pakistan hails astronaut milestone (South Asia, C) | 27 Indonesia rescue teams dig at Bogor mine (Southeast Asia, C) | 28 Thailand tourism rebounds (Southeast Asia, R) | 29 Vietnam factories await tariff clarity (Southeast Asia, R) | 30 Philippines storm relief continues (Southeast Asia, R) | 31 New Zealand dairy prices firm (Oceania, R) | 32 SpaceX Starship test flight set (North America, R) | 33 NASA Artemis timeline holds (North America, R) | 34 AI data-centre spending cools (Global, R) | 35 Nvidia suppliers feel chip chill (Global, R) | 36 OpenAI unveils new model tier (Global, R) | 37 Google AI chip orders reviewed (Global, R) | 38 Microsoft cloud growth steady (Global, R) | 39 Apple supply chain shifts (Global, R) | 40 Bitcoin steadies near range (Global, CL) | 41 Gold hits fresh high on haven bid (Global, C) | 42 Oil dips as demand worries grow (Global, R) | 43 UN urges mine safety probe (Global, R) | 44 WHO warns of winter flu surge (Global, R) | 45 Climate summit draft text divided (Global, R) | 46 Champions League late winners (Europe, R) | 47 World Cup 2026 ticket rush (North America, R) | 48 Hollywood box office tops charts (North America, R) | 49 Nobel week peace lecture (Europe, R) | 50 Arctic blast hits US Midwest (North America, CL).
def check_png_header(path):
    """Minimal PNG sanity check using only the stdlib: 8-byte signature + IHDR size."""
    try:
        with open(path, "rb") as f:
            head = f.read(33)
    except OSError as e:
        print("FATAL: cannot read %s: %s" % (path, e), file=sys.stderr)
        return False
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        print("FATAL: not a valid PNG file: %s" % path, file=sys.stderr)
        return False
    w = int.from_bytes(head[16:20], "big")
    h = int.from_bytes(head[20:24], "big")
    print("PNG header OK: %dx%d" % (w, h))
    return True


if __name__ == "__main__":
    sys.exit(main())
