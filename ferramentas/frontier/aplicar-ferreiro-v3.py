# Ferreiro v3: menu pulseiras (Series, tooltips, prompts) + Search + Popular.
# Uso: python aplicar-ferreiro-v3.py   (atualiza FTH-work/pt/*.csv)
import csv
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "FTH-work", "output")
DST = os.path.join(BASE, "FTH-work", "pt")
os.makedirs(DST, exist_ok=True)

V3 = {
    # prompts do cuff (print 6: "Select the one(s) to Craft.")
    "pac-text_2e4": {
        62: "Escolha p/ criar.",
        82: "{/c}Tirar Pulseira?",
        83: "{/c}Escolha Pulseiras p/ equipar",
        84: "{/c}Escolha Pulseiras p/ tirar",
        85: ("{/c}Sem mais Pulseiras\n"
              "nesta roupa de Poogie."),
        86: ("{/c}Escolha Pulseira p/ equipar.\n"
              "{c02}Nao equipa nesta roupa."),
        87: ("{/c}Escolha Pulseira p/ equipar.\n"
              "{c02}Sem slots livres nesta roupa."),
        88: "{/c}Escolha Pulseira p/ equipar.\n{c05}Slots Livres:1",
        89: "{/c}Escolha Pulseira p/ equipar.\n{c05}Slots Livres:2",
        90: "{c04}Voce nao tem Pulseiras",
        274: "Criar Pulseiras SA",
        275: "Criar Pulseiras SB",
        276: "Criar Pulseiras SC",
        277: ("Criar Pulseiras PA\n"
              "Precisa de {c05}Tickets Pulseira PA{/c}"),
        278: ("Criar Pulseiras PB\n"
              "Precisa de {c05}Tickets Pulseira PB{/c}"),
        279: ("Criar Pulseiras PC\n"
              "Precisa de {c05}Tickets Pulseira PC{/c}"),
        298: "Criar Pulseiras SZ",
        299: ("Criar Pulseiras PZ\n"
              "Precisa de {c05}Tickets Pulseira PZ{/c}"),
        342: "Criar Pulseiras Hiden.",
        343: ("Melhorar Pulseiras Hiden.\n"
              "{c05}Pulseiras Basicas{/c} necessarias."),
        344: ("Virar Pulseiras Verdadeiras.\n"
              "{c05}Joia Hiden{/c} necessaria."),
    },
    # series do cuff (print 5)
    "pac-text_dc4": {
        0: "Serie SA", 1: "Serie SB", 2: "Serie SC",
        3: "{c05}Serie PA{/c}", 4: "{c05}Serie PB{/c}",
        5: "{c05}Serie PC{/c}", 6: "Serie SZ",
    },
    # filtro corte/impacto (aba Popular)
    "pac-text_de8": {
        0: "Arma Cortante", 1: "Arma de Impacto",
    },
    # botao buscar generico (print 4: "L3 Search")
    "pac-text_244": {
        34: "Buscar",
    },
}

total = 0
for name, mapping in V3.items():
    dst = os.path.join(DST, name + ".csv")
    if os.path.exists(dst):
        rows = list(csv.reader(open(dst, encoding="utf-8")))
    else:
        rows = list(csv.reader(open(os.path.join(SRC, name + ".csv"),
                                       encoding="utf-8")))
    for idx, pt in mapping.items():
        rows[idx + 1][2] = pt
        total += 1
    with open(dst, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)
    print("OK %-16s +%d" % (name, len(mapping)))

print("TOTAL +%d celulas" % total)
