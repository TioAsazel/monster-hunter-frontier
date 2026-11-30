# Monster Hunter XX (Trilha 2 — base: MHXX/MHGU)

Local: `E:\Hydrajogos\monster-hunter-xx`
Trilha 1 (MHP3rd como base): `E:\Hydrajogos\monster-hunter-pc\LEIAME.md`.
Nada da Trilha 1 transfere para cá (outra engine/geração).

## Por que esta base
- MHXX/Double Cross tem o maior roster da série (~93 monstros): inclui Tri
  (Lagiacrus, Ceadeus, Alatreon) e MH4 (Gore Magala, Seregios, Frenzy/Apex).
- Recomendado: **MH Generations Ultimate (Switch)** — MHXX ocidentalizado,
  inglês oficial, HD nativo. Alternativa: MHXX 3DS (patch EN de fãs).

## Via nativa (sem emulador) — RecompLauncher 18/11
- **MHGU Recomp** (`recomplauncher.com/game/mhgurecomp`, src
  `github.com/morerokk/MHGURecomp`): MHGU recompilado da versão Switch,
  **com multiplayer**. É o caminho nativo da Trilha 2 (prioridade do usuário).
- MH4U no catálogo é só decompilação WIP (sem port jogável) — ignorar.
- Cada recomp é um jogo standalone: não se "fundem" exes; a união de conteúdo
  é a que o MHGU já tem (Tri+MH4 inclusos).

## Estado (atualizado 20/11)
- FASE 0 (OK via 3DS): MHXX JPN 3DS + update v1.4.0 EN (Dasding v5) em `isos/`
  (Title ID `0004000000197100`). MHGen Europe 3DS arquivado (dispensável — sem G-rank).
  Via Switch segue BLOQUEADA (tickets dummy nos NSPs; ver `RECOMP-STAGING.md`).
- FASE 1 (OK via 3DS): Azahar 2126.2 portable em
  `emuladores/azahar/2126.2/` (sucessor do Citra/PabloMK7). Boot testado 2x
  (base + com update .cia instalado via `azahar --install`). Launcher:
  `Jogar-MHXX-3DS.bat` (duplo clique).
- FASE 2 (parcial 20/11): PT-BR Dodogama instalada via LayeredFS em
  `%APPDATA%\Azahar\load\mods\0004000000197100\romfs\` (402 arquivos, 14,6 MB,
  fonte: traducao-limpa.zip em `ferramentas/ptbr-dodogama/`) + boot OK com mod
  ativo. Multiplayer: caminho = salas Azahar / VPN Hunsterverse (tutorial no
  pack SrKevyn) — teste live pendente com o usuário. DLCs/eventos do pack
  definitivo (2,3 GB no Drive) pendentes de download manual (link no
  `PESQUISA-PTBR-MONOBLOS.md` ou README do repo kevyngustin).
- FASE 3 (pendente): pack de quests custom da mesma engine (dias/semanas).
- FORA DE ESCOPO: portar monstros entre engines (meses por monstro, inviável).

## Limpeza 20/11 (jogo definitivo = MHXX 3DS via Azahar)
Removidos ~25 GB dispensáveis: zips fonte MHXX/MHGen/MH3U, rars Switch
(base+upd+savegame), staging `E:\MHGU-staging\`, `emuladores/mhgu-recomp/`,
firmware, `ferramentas/mh3u-port/` e `additional-content/`. Mantidos: ROM
`.3ds` + update `.cia` + Azahar + PT-BR + launchers/docs + hactool/keys
(p/ retomar a via Switch se surgir NSP válido). E: com ~105 GB livres.

## Regras
- Não redistribuir dumps/assets. Trabalhar em cópia; original intacto.
- Comando para retomar: "prossiga a trilha MHXX".
