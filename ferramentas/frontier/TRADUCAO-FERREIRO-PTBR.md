# Ferreiro — Traducao PT-BR (15 prints, 27/11/2026)

**STATUS 27/11 noite: APLICADO no cliente.** `MHF-Client/dat/mhfpac.bin`
rebuildado via FrontierTextHandler (10 secoes, 310 celulas PT, placeholders
validados, round-trip + extracao do bin instalado conferidos).
Backup do original em `MHF-Client/dat/mhfpac.bin.bak-ferreiro-20261127`.
Scripts: `aplicar-ferreiro-pt.py` (gera CSVs) + `rebuild-ferreiro-pt.py`.
Falta: teste no jogo (checklist abaixo).

Fonte: prints do usuario no Workshop (Mezeporta). Cliente Rain EN.
Bancos: UI chrome em `MHF-Client/dat/mhfpac.bin` (ECD -> JKR/HFI type 4 ->
`pac` 2.040.453 B,_all strings achadas no raw_); dialogos/NPC em
`MHF-Client/dat/mhfinf.bin` (ECD -> JKR/HFI -> `inf` 1.601.101 B,
`工房長` 12x). Saudacao exata do print 2
(`装備のことなら...` / `今日は何にするんでい?`) NAO achada nos
bancos decodificados (mhfdat/mhfpac/mhfinf/npc 512/load 192/txb raiz/
campaign/weapon/ryoudan/my_gallery) — candidata: overlay do exe,
extend/stage ou entrada inf ainda nao segmentada. Bytes p/ busca:
`装備のことなら`.cp932 = 919594f582cc82b182c682c882e7.

Regra cp932: sem acento, ASCII puro. `<<g>>`/`<<Gg>>` do jogo = `«g»`/`«Gg»`.

## Menu principal (print 3)
| EN (jogo) | PT-BR | Nota |
|---|---|---|
| Weapons | Armas | cabe (5<=7) |
| Armors | Armaduras | +3 chars, checar largura |
| Decorations | Decoracoes | sem ~, +1 char |
| Skill Cuff | Pulseira | curto p/ caber |
| Popular | Popular | igual |

## Criar arma (print 4)
| EN | PT-BR |
|---|---|
| Create Weapon | Criar Arma |
| Upgrade Weapon | Melhorar Arma |
| Evolution Weapons | Evoluir Armas |
| Premium Weapons | Armas Premium |
| Craft Weapons by using Hunting & Gathering Materials. | Crie armas com mats de caca e coleta. |

## Tipos de arma (print 5)
Sword & Shield->Espada e Escudo; Dual Swords->Espadas Duplas;
Great Sword->Espadao; Long Sword->Espada Longa; Hammer->Martelo;
Hunting Horn->Trompa; Lance->Lanca; Gunlance->Lanca-Arma;
Light Bowgun->Besta Leve; Heavy Bowgun->Besta Pesada; Bow->Arco.

## Lista de forja (prints 6-8)
- Select the weapon to craft. -> Escolha a arma p/ criar.
- Select the armor to craft. -> Escolha a armadura p/ criar.
- Info (mantido). Move->Mover. Zoom (mantido).
- Baseline Stats->Status Base. Equipped Stats->Status Equipado.
- Attack->Ataque. Length: Medium->Tam.: Medio.
- Sharpness (manter, sem espaco p/ barra).
- [Active Skill]->[Hab. Ativa]. Skill Info->Info Hab.
- Skill Pts Wep Hea Che Arm Wst Leg Cuff All -> Pts Hab Arma Cabe Peito Braco Cint Perna Puls Todas (abreviar se estourar: Cb/Pt/Br/Ci/Pn/Pu).
- Hunter Life->Vida de Cacador. Health +20->Saude +20.
- Hi-Speed Gathering->Coleta Rapida. Defense +20->Defesa +20.
- Back->Voltar.
- [Required Mats]->[Mats Necess.]. Needed Materials (banco)->Mats Necess.
- Machalite Ore->Minerio Machalita. Iron Ore->Minerio de Ferro.
- Earth Crystal->Cristal de Terra. Whetstone->Pedra de Amolar.
- Material Info->Info Material. Material Info Screen->Tela Info Material.
- Nomes de itens (Iron Katana, Bone Katana "Wolf", Festi Ikt, tickets C412, 5919・ストレガレヴィエ, 4619・ナギアリトロ etc.) MANTER — fase itens.
- Thunder->Trovao. Poison->Veneno.

## Evolucao / Extracao g (prints 11-13)
- Evolution Upgrades->Evolucao. Extract g->Extrair g. Extract Gg->Extrair Gg.
- Make Evolution Weapon Upgrades needs «g», «Gg» Currency -> Evoluir arma precisa de moeda «g», «Gg».
- Extract «g» Currency. -> Extrair moeda «g».
- Material/Held/Amount/Result -> Material/Com voce/Qtd/Result.
- Power Gem->Gema do Poder. Mid Power gem->Gema do Poder Media.
- Secret Power Gem->Gema do Poder Secreta. Heavy Power Gem->Gema do Poder Pesada.
- True Power Gem->Gema Poder Verdadeira. Divine Power Gem->Gema Poder Divina.
- Extract g Results->Resultado. Extract g Total->Total g.
- Select the number of items. -> Escolha a quantidade.
- Extract the selected items. -> Extrai os itens escolhidos.
- Auto select items for Extract. -> Auto-escolhe itens p/ extrair.
- Do you want to Extract? -> Extrair?
- Not enough Materials -> Sem materiais.
- Cannot Extract because of resulting excessive possession limit. -> Nao pode extrair: limite de posse.
- Requires a fee of $Gz. Confirm -> Custa $Gz. Confirma?
- Item missing -> Sem item.

## Armadura (print 15)
- Helmet->Capacete. Try On->Provar. Preview (mantido).
- Lv->Nv. Def (mantido). Fire->Fogo. Wat->Agua. Tnd->Trovao. Dra->Dragao. Ice->Gelo.
- Nomes de peca (Cepha Cap, Mosswine Mask...) MANTER — fase itens.
- 混沌のパオ (JP) -> manter ate fase itens.

## Saudacao (print 2)
- Master Blacksmith -> Mestre Ferreiro.
- 装備のことなら全てこの工房長にまかせな！ -> Equipamento? Deixa com este chefe ferreiro!
- 今日は何にするんでい？ -> O que vai ser hoje?
- Next -> Prox.
- Print 1: Blacksmith -> Ferreiro. Master Felyne -> Mestre Felyne.

## Como aplicar
1. Clonar FrontierTextHandler (tem compress_jkr_hfi + encrypt + headers.json).
2. Exportar CSVs pac (UI) e inf (dialogos) do cliente atual.
3. Aplicar tabela acima (fold sem acento, checar tamanhos; Armaduras/Decoracoes podem estourar — abreviar p/ Armadura/Decoracao se preciso).
4. Rebuild fr-mhfpac.bin (+ fr-mhfinf.bin p/ saudacao quando localizada), backup do original, dropar em MHF-Client/dat, boot test no jogo (conferir prints 3-15 + saudacao).
5. Nomes de itens/armas (prints 6/8/9/10/14/15) ficam p/ fase itens (mhfdat), nao neste lote.
