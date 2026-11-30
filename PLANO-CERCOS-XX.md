# Pack de cercos — base XX (20/11, headless)

## Inventário (verificado 20/11)
Nativo no MHXX/MHGU (já jogável, sem mod):
- **Jhen Mohran** — Heaven's Mount (nativo XX/GU)
- **Lao-Shan Lung** — nativo XX/GU (lista oficial MHGU; confirmar quest no balcão)

Ausentes no XX (última aparição):
- Shen Gaoren, Yama Tsukami (MHFU) · Ceadeus, Dire Miralis (MH3U/3G)
- Definitive Edition (Switch) já cobre 2 cercos MH4U: **Gogmazios**
  (Battlequarters) e **Dalamadur** (Speartip Crag) — vale p/ futuro Switch,
  não p/ 3DS. Shen/Yama/Ceadeus/Dire: sem cobertura conhecida em nenhum mod.

## O que dá p/ fazer no 3DS (Azahar, hoje)
1. **Jogar os 2 cercos nativos** (Lao + Jhen) — verificar quests no balcão.
2. **Quests custom estilo-cerco** com o que existe: variantes de Jhen
   (HP/ataque/tempo), arena multi-monstros, Lao+Jhen no mesmo ciclo.
   Toolchain 3DS: pack japonês (mhxx_questare → Quest_Construct (.arc) →
   Quedixx) via save (event.que/challenge.que), ou LayeredFS `.arc` direto
   no `load/mods/<tid>/` do Azahar (mesmo formato `.mib/.ext` do MHFU —
   conhecimento do PACK-P3rd transfere).
   Formato alternativo maduro: **MHGUQuestEditor** (Fexty12573, `.mib`/`.ext`
   + `.gmd`, auto-update de `vq/gq/gq2/tq.arc`) — porém alvos Switch;
   p/ 3DS adaptar paths ou usar o toolchain japonês.
3. **Limite honesto**: portar Lao/Shen/Yama/Ceadeus DE VERDADE p/ 3DS =
   mapa + IA + mecânica de cerco (balista/canhão, repelir) — meses por
   monstro, fora de escopo (mesma barreira do Monoblos).
   Ressalva: quests custom no 3DS tendem a **não funcionar online**
   (relato da cena: MP de modificadas só no Switch).

## Multiplayer do pack
- Salas do Azahar ou VPN Hunsterverse (tutorial Formiga Runnn).
- Quests custom: testar MP caso a caso; DefEd no Switch exige mesmo
  release + mesmos monstros em todo o lobby (regra p/ o futuro Switch).

## Ferramental staged (20/11, sem abrir jogo)
- `ferramentas/quest-editor/0.3.0/` — MHGUQuestEditor 0.3.0 (Fexty12573,
  Qt; lê `.arc` de quest + edita `.mib/.ext` + `.gmd`, auto-update de
  `vq/gq/gq2/tq.arc`). Alvo = versão Switch; p/ 3DS usar paths LayeredFS
  (`load/mods/<tid>/`) ou toolchain JP (mhxx_questare/Quest_Construct/Quedixx).
- NCSD do nosso `.3ds` parseado via script (NCSD✓ NCCH✓ part0 2,3 GB);
  romfs interno com IVFC fora do padrão esperado (magic_number 0x10000) —
  extração adiada p/ ctrtool/HackingToolkit3DS (não reinventar).
  Nota: ROM boota sem AES keys no Azahar → conteúdo descriptografado.

## Ordem de execução
1. ~~Usuário: confirmar quests Lao + Jhen no balcão~~ → expandido: 4 jogos.
2. Solo: montar quests custom Jhen/Lao (variantes + arena) em LayeredFS.
3. Com dump Switch: migrar o pack p/ MHGU (MHGUQuestEditor) + DefEd
   (Gogmazios/Dalamadur) — aí são 4 cercos no mesmo jogo.

## Parque de cercos 3DS (20/11 — todos bootados no Azahar)
| Jogo | Launcher | Cercos nativos | Title ID |
|---|---|---|---|
| MHXX JPN + upd EN | `Jogar-MHXX-3DS.bat` (+PT-BR) | Jhen Mohran, Lao-Shan Lung | `0004000000197100` |
| MH3U Europe | `Jogar-MH3U.bat` | Jhen Mohran, Ceadeus, Dire Miralis | `00040000000B1D00` |
| MH4U Europe | `Jogar-MH4U.bat` | Gogmazios, Dalamadur, Shah Dalamadur | `0004000000126100` |
Total: **7 cercos** em 3 jogos no mesmo emulador (boot 45s cada, sem erro).
## Futuro: MHFrontier (jogo único) — VIÁVEL, staged 20/11
Máximo de cercos num jogo só: Lao(+Ashen)/Shen/Yama(+Kurai)/Fatalis(+Crimson/
White)/Monoblos(+White) + exclusivos (Raviente, Laviente, Duremudira...).
NÃO tem Jhen/Ceadeus/Dire/Gog/Dalamadur (sem evidência no roster de 181
monstros) — esses ficam no quarteto 3DS/MHFU. Cobertura total = Frontier +
4 jogos atuais.
Stack (Erupe v9.4.1, jul/2026, ativo): servidor Go open-source, migrações
automáticas, setup wizard web, idioma EN suportado, 1-click via Docker.
Staged em `ferramentas/frontier/`: 1-click-setup + `erupe-9.4.1/` (Windows) +
quest pack aplicado em `Monster-Hunter-Frontier-1-click-setup-main/bin/`
(54.977 quests + scenarios + rengoku_data.bin).
Máquina verificada 20/11: Win11 Pro, WSL2 Ubuntu OK, 31 GB RAM, disco OK.
Falta (manual, com o usuário): 1) instalar Docker Desktop (admin, WSL2);
Falta (manual, com o usuário): 1) instalar Docker Desktop (admin, WSL2);
— DESNECESSÁRIO: caminho nativo Windows funcionou sem Docker —
2) obter cliente MHF (comunidades/Discord) + pack de quests (JÁ APLICADO);
3) subir os serviços (comandos abaixo) e apontar o cliente p/ 127.0.0.1.

## Checkpoint 20/11 — SERVIDOR NO AR, pausado p/ amanhã
- Postgres 17 portátil em `ferramentas/frontier/pgsql/` + `pgdata/`
  (user postgres / senha `erupe-local`, db `erupe`, trust local).
- Erupe 9.4.1 bootou 100%: `Finished starting Erupe`, channels 1–8
  (54001–54008) + entrance 53310 + sign 53312 + API 8080. Prova em
  `ferramentas/frontier/erupe-err.log`. Parado com pg_ctl stop 22:0x.
- `config.json` em `ferramentas/frontier/erupe-9.4.1/` (Host 127.0.0.1,
  ClientMode ZZ, EN, BinPath absoluto, AutoCreateAccount true).
- RETOMAR AMANHÃ (2 comandos, nesta ordem):
  1. `"...\\pgsql\\pgsql\\bin\\pg_ctl.exe" -D "...\\pgdata" -l "...\\pgdata\\logfile" start`
  2. `Start-Process "...\\erupe-9.4.1\\erupe-ce.exe"` (workdir = a pasta do exe)
  3. Cliente MHF: `host.txt` → 127.0.0.1, `mhf.exe`, conta auto-criada.
- Pendente: cliente MHF (usuário), 1º login, teste de cerco (Lao recomendado).
