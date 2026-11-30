# Gera os CSVs PT-BR do ferreiro (fase 1) a partir dos CSVs extraidos.
# Uso: python aplicar-ferreiro-pt.py   (gera FTH-work/pt/*.csv)
# Depois: importar via FrontierTextHandler, rebuild, instalar, boot test.
import csv
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "FTH-work", "output")
DST = os.path.join(BASE, "FTH-work", "pt")
os.makedirs(DST, exist_ok=True)

W = {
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
}

TRANS = {
    # abas do ferreiro (print 3)
    "pac-text_2d0": {
        0: "Armas", 1: "Armaduras", 2: "Decoracoes", 3: "Pulseira",
        4: "Popular", 5: "Informacoes",
    },
    # listas de tipos de arma + slots (prints 5/15)
    "pac-text_2c0": {
        0: W["Sword & Shield"], 1: W["Dual Swords"], 2: W["Great Sword"],
        3: W["Long Sword"], 4: W["Hammer"], 5: W["Hunting Horn"],
        6: W["Lance"], 7: W["Gunlance"], 8: W["Light Bowgun"],
        9: W["Heavy Bowgun"], 10: W["Bow"],
        11: "Capacete", 12: "Peito", 13: "Bracos", 14: "Cintura",
        15: "Pernas",
    },
    "pac-text_2dc": {
        0: W["Sword & Shield"], 1: W["Dual Swords"], 2: W["Great Sword"],
        3: W["Long Sword"], 4: W["Hammer"], 5: W["Hunting Horn"],
        6: W["Lance"], 7: W["Gunlance"], 8: W["Switch Axe F"],
        9: W["Tonfa"], 10: W["Light Bowgun"], 11: W["Heavy Bowgun"],
        12: W["Bow"],
    },
    "pac-text_2e0": {
        0: W["Sword & Shield"], 1: W["Dual Swords"], 2: W["Great Sword"],
        3: W["Long Sword"], 4: W["Hammer"], 5: W["Hunting Horn"],
        6: W["Lance"], 7: W["Gunlance"], 8: W["Switch Axe F"],
        9: W["Tonfa"], 10: W["Magnet Spike"], 11: W["Light Bowgun"],
        12: W["Heavy Bowgun"], 13: W["Bow"],
    },
    # menu do ferreiro (prints 3/4/11/12)
    "pac-menu-smith": {
        0: "Criar Arma", 1: "Melhorar Arma", 2: "Criar Armadura",
        3: "Melhorar Armadura", 4: "Criar Decoracao",
        5: "Colocar Decoracao", 6: "Tirar Decoracao",
        7: "Destruir Decoracao", 8: "Armad. Cabeca", 9: "Armad. Peito",
        10: "Armad. Bracos", 11: "Armad. Cintura", 12: "Armad. Pernas",
        13: "Criar Pulseira", 14: "Equipar Pulseira", 15: "Tirar Pulseira",
        16: "Sem Pulseira p/ criar", 17: "{K011}Info", 18: "Info",
        19: "Criar Sigilo", 20: "Gravar Sigilo", 21: "Tirar Sigilo",
        22: "Criar Pulseira", 23: "Pulseira G", 24: "Equipar Pulseira",
        25: "Tirar Pulseira", 26: "Criar Pulseira", 27: "Pulseira G",
        28: "Pulseira Zenith", 29: "Equipar Pulseira", 30: "Tirar Pulseira",
        31: "Criar Sigilo", 32: "{c05}Sigilos Premium{/c}",
        33: "Sigilos Zenith", 34: "Gravar Sigilo", 35: "Tirar Sigilo",
        36: "Criar Arma", 37: "{c05}Armas Premium{/c}",
        38: "Criar Armadura", 39: "{c05}Armadura Premium{/c}",
        40: "Colocar Deco Gato", 41: "Tirar Deco Gato",
        42: "Colocar Decoracao", 43: "Tirar Decoracao",
        44: "Criar Decoracao", 45: "Fundir Decos",
        46: "Criar Sigilo", 47: "Colocar Sigilo",
        74: "Criar Sigilo T.", 75: "Colocar Sigilo T.",
        76: "Tirar Sigilo T.", 77: "Armas da Torre",
        78: "Armadura da Torre", 79: "Armadura Exotica",
        80: "Criar Armadura", 81: "Melhorar Armadura",
        82: "Armadura Gou", 83: "Armadura Rank G",
        84: "Refinar Armadura G", 85: "Armadura Exotica",
        86: "Armadura Especial", 87: "{c05}Armadura Premium{/c}",
        88: "Transmog", 89: "Armadura Zenith",
        90: "Aplicar Transmog", 91: "Liberar Transmog",
        92: "Tirar Transmog", 93: "Padrao", 94: "Evento",
        95: "{c05}Cobranca{/c}", 96: "Liberado",
        97: "Criar Arma", 98: "Melhorar Arma", 99: "Armas Gou",
        100: "Armas Supremas G", 101: "Armas Rank G",
        102: "Armas Nivel GR", 103: "Armas Exoticas",
        104: "Evoluir Armas", 105: "{c05}Armas Premium{/c}",
        106: "Armas Zenith", 107: "Result. Fusao",
        108: "{c02}[Enviar p/ Caixa]{/c}",
        117: "Escolha a gema p/ criar.",
        118: "Quantas?\n\n　{k00}Confirmar",
        119: "Sem gemas p/ fazer",
        120: "Criar Decoracao", 121: "Decos G", 122: "Decos SP",
        123: "Decos Rank G", 124: "Refinar Decos GX",
        125: "Colocar Decoracao", 126: "Tirar Decoracao",
        127: "Frasco Poder", 128: "Frasco Elem.", 129: "Frasco Status",
        130: "Frasco Atordoar", 132: "Tirar Tudo", 133: "Usando",
        134: "Criar Tudo", 136: "{K011}Detalhes Origem",
        137: "Detalhes Origem", 138: "[Arma Origem]", 139: "{k00}Criar",
        140: ("Confirmar arma origem.\n\n"
               "                      {k03}Trocar Detalhes"),
        141: "Trocar Mat.", 142: "Mostrar Tudo", 143: "Monstro",
        144: "Festival Cacador", 145: "Conteudo", 146: "Eventos",
        147: "Outros", 148: "Criar Pulseira", 149: "Pulseira G",
        150: "Pulseira Zenith", 151: "Pulseiras Hiden",
        152: "Equipar Pulseira", 153: "Tirar Pulseira",
        154: "Max. 2 pulseiras no total.",
    },
    # prompts de forja (prints 4/6/8/11/15)
    "pac-text_2e4": {
        5: ("Escolha arma p/ melhorar\n\n"
            "                       {k03}Info"),
        6: ("Escolha a melhoria p/ criar\n\n"
            "                       {k03}Info"),
        7: ("Escolha armadura p/ melhorar\n\n"
            "                       {k03}Info"),
        15: "[Mats Necess.]",
        16: "[Mats Consumidos]",
        46: ("{/c}Escolha a arma p/ criar.\n\n"
             "                       {k03}Info"),
        47: ("{/c}Escolha a armadura p/ criar.\n\n"
             "                       {k03}Info"),
        125: ("{c05}Criar{/c} armas com\n"
              "mats de caca e coleta."),
        126: ("{c05}Melhorar{/c} armas criadas\n"
              "inclui\n"
              "{c05}≪Melhoria Arma Rank G≫{/c}"),
        127: ("Criar armas Gou\n"
              "precisa de mats de monstros {c05}Gou{/c}"),
        128: ("Criar armas {c05}Supremacia Rank G{/c}\n"
              "precisa de moeda {c05}≪Gz≫{/c}."),
        129: ("Criar armas {c05}Rank G{/c}\n"
              "precisa de moeda {c05}≪Gz≫{/c}"),
        130: ("Subir nivel de arma {c05}Rank G{/c}\n"
              "precisa de moeda {c05}≪Gz≫{/c}"),
        131: ("Criar armas exoticas\n"
              "precisa de mats {c05}exoticos{/c}."),
        132: ("{c05}Evolucao{/c} de armas\n"
              "e extracao {c05}≪g≫{/c}"),
        133: "Criar armas {c05}Premium{/c} etc...",
        134: ("Criar armas Zenith\n"
              "precisa de mats {c05}Zenith{/c}."),
        135: ("Criar armaduras basicas e Provar\n"
              "(algumas precisam de mats\n"
              "de caca e coleta)."),
        136: ("{c05}Melhorar{/c} armaduras criadas\n"
              "precisa de mats de caca e coleta"),
        137: "Mudar a {c05}aparencia{/c} da armadura",
        138: ("Criar armadura rank {c05}Gou{/c}\n"
              "precisa de mats {c05}Gou{/c}"),
        139: ("Criar armadura {c05}Rank G{/c}\n"
              "precisa de moeda {c05}≪Gz≫{/c}."),
        140: ("Refinar armaduras {c05}Rank G{/c} no max.\n"
              "em decoracoes."),
        141: ("Criar armaduras exoticas\n"
              "precisa de mats {c05}exoticos{/c}."),
        142: ("Criar armaduras Zenith\n"
              "precisa de mats {c05}Zenith{/c}."),
        143: ("Criar armaduras {c05}de Guilda, Evento{/c}\n"
              "{c05}SP e Hiden{/c}"),
        144: "Criar armaduras {c05}Premium{/c} etc...",
        146: "Precisa de mats e $Gz \nConfirma ?",
        147: "{/c}Precisa de mats e $Gz \n{/c}Confirma ？",
        148: "{/c}Precisa de mats e $Gg \n{/c}Confirma ？",
        149: "Esta armadura nao refina",
        167: "{/c}Colocar decoracoes.\nConfirma?",
        168: "{/c}Tirar decoracoes.\nConfirma?",
        183: "[Melhorar Itens]",
        184: "Custo",
        187: "[Ajustar Itens]",
        190: ("{c02}Sem slots p/\n"
              "colocar decoracao."),
        213: "Sem mudanca",
        214: "Mats necessarios",
        216: "Sim 　　             Nao",
        218: "Com voce",
    },
    # rodape + stats (prints 6/7)
    "pac-text_244": {
        238: "{k15}{k16}{k17}{k18}Mover\n    {k21}{k22}Zoom",
        239: "{k01}Voltar",
        432: "Info Mercado",
        437: "{k301}Status Base",
        438: "{k301}Status Equipado",
        439: "Info",
        440: "{k05} {k08}　Trocar Lista",
    },
    # material info / try on (print 8/15)
    "pac-text_324": {
        17: "{c04}Info Material",
        19: "{c03} Provar{/c}",
        20: "{c03} Tirar {/c}",
        21: "Mostrar Arma",
        22: "Esconder Arma",
        23: "Mostrar Menu Compra",
        24: "Tela Info Material",
    },
    # extracao g/Gg (prints 11-13)
    "pac-text_b48": {
        0: "{c05}Material", 1: "{c05}Com voce", 2: "{c05}Qtd.",
        3: "{c05}Result.", 4: "Extrair", 6: "Extracao auto",
        7: "{c05}Resultado g {/c}%10dg",
        9: "Escolha a quant.",
        10: "Extrair?",
        11: "[Melhorar Armas Evol.]",
        12: "Escolha o num. de itens.",
        13: "Extrai os itens escolhidos.",
        14: "Auto-escolhe itens p/ extrair.",
        15: "Sem item",
        16: ("{/c}[Nivel +]:\n"
              "Nivel da arma sobe e\n"
              "aumenta o poder geral."),
        17: "{/c}Custa $g.\nConfirma?",
        18: "So evolui Armas Evol.",
        19: "Arma Evol. nao evolui",
        20: "Sem g",
        21: "HR insuficiente",
        22: "So arma Rank G evolui",
        23: "Esta arma Rank G nao evolui",
        24: "Sem Gzenny",
        25: "Sem materiais",
        26: "[Melhorar Arma]",
        27: "{c04}Pronto p/ criar!{c01}",
        38: "Nao evolui mais.",
        41: "{/c}Custa $Gz.\nConfirma?",
        60: "{c05}Resultado Gg {/c}%10dg",
        62: "Sem Gg",
        63: "{/c}Custa $Gg.\nConfirma?",
        64: ("Nao pode extrair:\n"
              "limite de posse."),
        65: "{k01}Voltar",
        66: "{c05}Total g   {/c}%10dg",
        67: "{c05}Total Gg{/c}%10dGg",
        68: "{c05}Total g   {c02}%10dg{/c}",
        69: "{c05}Total Gg {c02}%10dGg{/c}",
    },
    # busca/filtros (apoio a forja)
    "pac-text_b98": {
        0: "<<Busca Arma>>", 1: "<<Busca Armadura>>",
        2: "<<Busca Inversa>>", 3: "<<Busca Decoracao>>",
        4: "<<Busca Pulseira>>",
        5: "{k301} Limpar", 6: "{k10} Buscar",
        7: "{k147} Operacoes",
        8: "Digite voce", 9: "Tudo",
        11: "Acima", 12: "Abaixo", 13: "※Meia largura",
        15: "Sem cobranca", 16: "Busca texto", 17: "Raridade",
        18: "Cond. Extracao", 19: "Espadachim", 20: "Atirador",
        21: "Ambos", 22: "Atrib. Normal", 23: "Tipo Status",
        24: "Ataque", 25: "Afinidade", 26: "Num. Slots",
        27: "Defesa", 28: "Tipo Equipado", 29: "Hab. Sistema A",
        30: "Hab. Sistema B", 31: "Sistema Zenith",
        32: "Slots Necess.", 33: "Mats Necess.", 34: "Zenny Necess.",
        35: "Sem resultados", 36: "Decos encontradas!",
        37: "%s coletado, enviado ao item.",
        38: "%s coletado, enviado a caixa.",
        39: "%s coletado, enviado a caixa extra.",
        40: "Deco nao recuperada.",
        41: " Sim",
        42: "Arma G melhorada!",
        43: "Falha ao melhorar arma G...",
        44: "Gz necessarios",
        48: "Pts Hab A", 49: "Pts Hab B", 50: "Nao buscar",
        54: "Sem hab. definida.",
        55: "Busque hab. com\no texto digitado.",
        56: ("Decos refinadas nao buscadas.\n"
              "Busque em 'Refinar Decos GX'"),
        57: "So decos refinadas.",
    },
}

XPATH = {
    "pac-menu-smith": "pac/menu/smith",
    "pac-text_2c0": "pac/text_2c0",
    "pac-text_2d0": "pac/text_2d0",
    "pac-text_2dc": "pac/text_2dc",
    "pac-text_2e0": "pac/text_2e0",
    "pac-text_2e4": "pac/text_2e4",
    "pac-text_244": "pac/text_244",
    "pac-text_324": "pac/text_324",
    "pac-text_b48": "pac/text_b48",
    "pac-text_b98": "pac/text_b98",
}

total = 0
for name, mapping in TRANS.items():
    src = os.path.join(SRC, name + ".csv")
    rows = list(csv.reader(open(src, encoding="utf-8")))
    assert rows[0] == ["index", "source", "target"], name
    for idx, pt in mapping.items():
        r = rows[idx + 1]
        assert int(r[0]) == idx, (name, idx)
        r[2] = pt
        total += 1
    dst = os.path.join(DST, name + ".csv")
    with open(dst, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(rows)
    print("OK %-20s %d linhas PT" % (name, len(mapping)))

print("TOTAL %d celulas PT em %d arquivos" % (total, len(TRANS)))
