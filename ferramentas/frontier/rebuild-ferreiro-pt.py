# Rebuild de mhfpac.bin com as traducoes PT-BR do ferreiro.
# Uso: python rebuild-ferreiro-pt.py
# Saida: FTH-work/mhfpac-ptbr.bin (comprimido + encriptado, pronto p/ o jogo)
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

SECTIONS = [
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
]

headers = os.path.join(FTH, "src", "headers.json")
working = os.path.join(WORK, "_work_mhfpac.bin")
shutil.copy2(os.path.join(WORK, "data", "mhfpac.bin"), working)

applied = 0
for csv_name, xpath in SECTIONS:
    csv_path = os.path.join(WORK, "pt", csv_name)
    result = import_from_csv(
        input_file=csv_path,
        output_file=working,
        output_path=working,
        compress=False,
        encrypt=False,
        xpath=xpath,
        headers_path=headers,
        fold_unsupported_chars=False,
    )
    if result is not None:
        applied += 1
    print("aplicado %-22s %s" % (xpath, "OK" if result is not None else "VAZIO?"))

raw = open(working, "rb").read()
compressed = compress_jkr_hfi(raw)
out = encrypt(compressed)
out_path = os.path.join(WORK, "mhfpac-ptbr.bin")
open(out_path, "wb").write(out)
os.remove(working)
print("secoes: %d/%d  saida: %s (%d B)" % (applied, len(SECTIONS), out_path, len(out)))
