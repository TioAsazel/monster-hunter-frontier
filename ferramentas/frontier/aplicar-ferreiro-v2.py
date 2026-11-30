# Ferreiro v2: varre TODAS as copias dos rotulos + rodapes 244 + headers dat.
# Uso: python aplicar-ferreiro-v2.py   (atualiza FTH-work/pt/*.csv)
import csv
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "FTH-work", "output")
DST = os.path.join(BASE, "FTH-work", "pt")

LABELS = {
    "Sword & Shield": "Espada e Escudo",
    "Dual Swords": "Espadas Duplas",
    "Great Sword": "Espadao",
    "Long Sword": "Espada Longa",
    "Hammer": "Martelo",
    "Hunting Horn": "Trompa",
    "Lance": "Lanca",
    "Gunlance": "Lanca-Arma",
    "Switch Axe F": "Machado V. F",
    "Tonfa": "Tonfa",
    "Magnet Spike": "Lanca Magnet.",
    "Light Bowgun": "Besta Leve",
    "Heavy Bowgun": "Besta Pesada",
    "Bow": "Arco",
    "Helmet": "Capacete",
    "Chest": "Peito",
    "Arms": "Bracos",
    "Waist": "Cintura",
    "Legs": "Pernas",
}

# secoes pac varridas por igualdade exata (todas as copias da lista)
SWEEP = [
    "pac-text_344", "pac-text_510", "pac-text_5ec", "pac-text_6a4",
    "pac-text_6c", "pac-text_860", "pac-text_940", "pac-text_af8",
    "pac-text_b58", "pac-text_ba0", "pac-text_c30", "pac-text_ce8",
    "pac-text_d90", "pac-text_d94", "pac-text_670", "pac-text_9b8",
    "pac-text_330",
]
# arquivos dat (headers de tipos dentro da tabela de nomes)
SWEEP_DAT = ["dat-weapons-melee-name", "dat-weapons-ranged-name"]

EXTRA = {
    # rodapes da forja (teste 27/11: ainda EN)
    "pac-text_244": {
        530: ("{k15}{k16}{k17}{k18}Mover\n"
              "    {k21}{k22}Zoom\n"
              "      {k10}Previa"),
        532: ("Alternar Vista      {k10}\n"
              "Tirar Prova       {k04}\n"
              "Criar Prova        {k07}"),
    },
}

os.makedirs(DST, exist_ok=True)
total = 0
touched = set()

for name in SWEEP + SWEEP_DAT:
    src = os.path.join(SRC, name + ".csv")
    if not os.path.exists(src):
        print("AUSENTE", name)
        continue
    rows = list(csv.reader(open(src, encoding="utf-8")))
    n = 0
    for r in rows[1:]:
        if len(r) > 1 and r[1] in LABELS and not r[2]:
            # nao sobrescreve o que a v1 ja traduziu
            r[2] = LABELS[r[1]]
            n += 1
    # mescla com o pt/ existente da v1 (se houver)
    dst = os.path.join(DST, name + ".csv")
    if os.path.exists(dst):
        old = list(csv.reader(open(dst, encoding="utf-8")))
        for ro, rn in zip(old[1:], rows[1:]):
            if ro[2] and not rn[2]:
                rn[2] = ro[2]
    with open(dst, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)
    total += n
    touched.add(name)
    print("OK %-24s +%d rotulos" % (name, n))

for name, mapping in EXTRA.items():
    dst = os.path.join(DST, name + ".csv")
    if not os.path.exists(dst):
        rows = list(csv.reader(open(os.path.join(SRC, name + ".csv"),
                                       encoding="utf-8")))
    else:
        rows = list(csv.reader(open(dst, encoding="utf-8")))
    for idx, pt in mapping.items():
        rows[idx + 1][2] = pt
        total += 1
    with open(dst, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)
    touched.add(name)
    print("OK %-24s +%d extras" % (name, len(mapping)))

print("TOTAL +%d celulas em %d arquivos" % (total, len(touched)))
