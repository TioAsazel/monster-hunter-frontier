# MHGU Recomp — staging Trilha 2 (19/11)

Port nativo de MHGU (Switch 1.4.0) p/ Windows/Linux/Android, estático recompilado
(morerokk/MHGURecomp, MIT). **Status upstream: totalmente jogável SP+MP.**

## Instalado aqui
- `emuladores/mhgu-recomp/0.17.8/` — release **0.17.8** Windows (45 MB zip guardado
  ao lado; `mhgurecomp.exe` + `mhgugame.dll` + Vulkan/SDL3).
- Launcher: `Jogar-MHGU-Recomp.bat` (checa dump antes de abrir).

## Monoblos (Definitive Edition) — via emulador, NÃO via Recomp (19/11)
- Installer **v3.0.0** staged em `ferramentas/defed/` (SHA256 OK, só código).
- Monoblos: 6 quests (HR★7 x2, G★4 x1, Vila★10 x3). Roadmap cobre os "sem par"
  da FASE B (White Monoblos, Pink Rathian, Azure, Blue Kut-Ku, Purple Gypceros...).
- Requer Eden/Ryujinx (exefs+IPS não aplicam no Recomp). Ver
- `PESQUISA-PTBR-MONOBLOS.md`.

## O que falta (usuário — dump próprio)
1. Dump do **seu** MHGU de Switch, update **1.4.0**, extraído em `exefs/` + `romfs/`
   (romfs = base + arquivos do update por cima; Ryujinx faz isso em
   clique-direito > extrair com patches).
2. Copiar `exefs/` + `romfs/` p/ dentro de `emuladores/mhgu-recomp/0.17.8/data/`.
3. Rodar o launcher. Save fica em `%APPDATA%\MHGURecomp\save\save_0\`
   (`Export save` de vez em quando como backup).

## Requisitos PC (esta máquina OK)
CPU com AVX2 (2013+), GPU com Vulkan 1.2 (RX 7600 OK), 4 GB RAM. Sem emulador.

## Multiplayer (quando o dump estiver pronto)
- Mesma rede/VLAN (ZeroTier): funciona sem config — hub aparece em
  "Local Wireless" (jogo finge ser Switch próximo).
- Internet: host abre **porta 39500 TCP+UDP**; clientes põem o IP no
  `mhgurecomp.ini` (`Join=`). Ou usar o servidor LDN pré-carregado / chave
  de matchmaking no menu F1 p/ grupo fechado.
- Extras do port: monstros pequenos sincronizados, HP por nº de jogadores,
  quests da vila jogáveis no hub (L/R no balcão), fast-forward em cutscenes (A).

## PT-BR — pesquisa 19/11 (sem projeto pronto p/ Recomp)
- MHGU **não tem PT-BR oficial** (só EN/FR/DE/IT/ES + chinês).
- Existe PT-BR da **Dodogama Team p/ MHXX de 3DS** (via Citra; pacote SrKevyn
  mai/2026 c/ DLCs + online Hunsterverse) — arquivos de 3DS, **não serve
  direto no Recomp de Switch**; adaptação é pesquisa futura (comparar tabelas
  de texto MHXX 3DS vs MHGU Switch).
- Kiranico/MHGU Database: sem PT (só EN + europeus).
- Caminho provável: mod Forge de tradução no Recomp (mods de emulador quase
  todos funcionam) ou portar o glossário Dodogama. Requer dump primeiro.

## Bloqueio 20/11 — tickets dummy nos NSPs atuais (verificado)
- Base v0 + UPD 1.4.0 extraídos p/ `E:\MHGU-staging\` (NSPs íntegros, PFS0 OK,
  headers OK). Porém os `.tik` internos são **placeholder**: varredura exaustiva
  (todo offset do ticket × master_key 00–13 + hactool referência) nunca abre PFS0.
- Staging limpo: só os 2 NSPs em `E:\MHGU-staging\`. E: com ~80 GB livres.
- Recomp 0.17.9 consolidado em `emuladores/mhgu-recomp/0.17.9/` + launcher
  corrigido (`Jogar-MHGU-Recomp.bat` prefere 0.17.9). hactool 1.4.0 + prod.keys
  + title.keys em `ferramentas/hactool/` (+ cópia em `%USERPROFILE%\.switch\`).
- **Validador**: `ferramentas/Testar-NSP-MHGU.py <arquivo.nsp>` → VALIDO/DUMMY
  em segundos (abre header via XTS, testa titlekey do ticket; em VALIDO já grava
  a key em title.keys). Uso: `python ferramentas\Testar-NSP-MHGU.py novo.nsp`.
- Próximo: nova release do base (mesmo Title ID `0100770008DD8000`) → validar →
  `Extrair-Dump-MHGU.ps1` (merge base+upd em `...0.17.9\...\data\`) → launcher.
  Manter o UPD.rar atual (serve p/ parear com base de outra fonte).

## Não-verificado sem usuário
Dump destravado, boot com romfs real, multiplayer real, PT-BR.
