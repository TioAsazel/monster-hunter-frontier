# Rebuild v2: mhfpac.bin (todas as secoes PT) + mhfdat.bin (headers de tipos).
# Uso: python rebuild-ferreiro-v2.py
import os
import shutil
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
FTH = os.path.join(BASE, "FrontierTextHandler")
WORK = os.path.join(BASE, "FTH-work")
sys.path.insert(0, FTH)

from src.import_data import import_from_csv  # noqa: E402
from src.jkr_compress import compress_jkr_hfi  # noqa: E402
from src.crypto import encrypt  # noqa: E402

PAC_SECTIONS = [
    ("pac-menu-smith.csv", "pac/menu/smith"),
    ("pac-text_2c0.csv", "pac/text_2c0"),
    ("pac-text_2d0.csv", "pac/text_2d0"),
    ("pac-text_2dc.csv", "pac/text_2dc"),
    ("pac-text_2e0.csv", "pac/text_2e0"),
    ("pac-text_2e4.csv", "pac/text_2e4"),
    ("pac-text_244.csv", "pac/text_244"),
    ("pac-text_324.csv", "pac/text_324"),
    ("pac-text_b48.csv", "pac/text_b48"),
    ("pac-text_b98.csv", "pac/text_b98"),
    ("pac-text_344.csv", "pac/text_344"),
    ("pac-text_510.csv", "pac/text_510"),
    ("pac-text_5ec.csv", "pac/text_5ec"),
    ("pac-text_6a4.csv", "pac/text_6a4"),
    ("pac-text_6c.csv", "pac/text_6c"),
    ("pac-text_860.csv", "pac/text_860"),
    ("pac-text_940.csv", "pac/text_940"),
    ("pac-text_af8.csv", "pac/text_af8"),
    ("pac-text_b58.csv", "pac/text_b58"),
    ("pac-text_ba0.csv", "pac/text_ba0"),
    ("pac-text_c30.csv", "pac/text_c30"),
    ("pac-text_ce8.csv", "pac/text_ce8"),
    ("pac-text_d90.csv", "pac/text_d90"),
    ("pac-text_d94.csv", "pac/text_d94"),
    ("pac-text_670.csv", "pac/text_670"),
    ("pac-text_9b8.csv", "pac/text_9b8"),
    ("pac-text_330.csv", "pac/text_330"),
    ("pac-text_dc4.csv", "pac/text_dc4"),
    ("pac-text_de8.csv", "pac/text_de8"),
]

DAT_SECTIONS = [
    ("dat-weapons-melee-name.csv", "dat/weapons/melee/name"),
    ("dat-weapons-ranged-name.csv", "dat/weapons/ranged/name"),
]

headers = os.path.join(FTH, "src", "headers.json")


def build(src_bin, sections, out_name):
    working = os.path.join(WORK, "_work.bin")
    shutil.copy2(os.path.join(WORK, "data", src_bin), working)
    applied = 0
    for csv_name, xpath in sections:
        csv_path = os.path.join(WORK, "pt", csv_name)
        result = import_from_csv(
            input_file=csv_path, output_file=working, output_path=working,
            compress=False, encrypt=False, xpath=xpath,
            headers_path=headers, fold_unsupported_chars=False,
        )
        if result is not None:
            applied += 1
    raw = open(working, "rb").read()
    out = encrypt(compress_jkr_hfi(raw))
    out_path = os.path.join(WORK, out_name)
    open(out_path, "wb").write(out)
    os.remove(working)
    print("%s: %d/%d secoes -> %s (%d B)"
          % (src_bin, applied, len(sections), out_name, len(out)))


build("mhfpac.bin", PAC_SECTIONS, "mhfpac-ptbr.bin")
build("mhfdat.bin", DAT_SECTIONS, "mhfdat-ptbr.bin")
