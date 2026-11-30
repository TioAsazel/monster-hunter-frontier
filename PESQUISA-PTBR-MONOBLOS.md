# MHXX — PT-BR e Monoblos: pesquisa e decisão (19/11, solo, sem dump)

## Recomp staging
- MHGU Recomp **0.17.8** (latest verificado 19/11) em `emuladores/mhgu-recomp/0.17.8/`.
- Status upstream: fully playable SP+MP; mods de emulador quase todos funcionam + Forge.

## PT-BR — caminhos
1. **Dodogama Team (3DS)**: PT-BR v1.2 p/ MHXX 3DS (E4T, Zirconis_Hunter, jan/2026,
   Beta Aberta, jogável do início ao fim com restos em EN). Formato 3DS
   (layeredFS/Citra ou patch). Precedente de reuso: MHGUCope 3DS é baseado nos
   arquivos dessa tradução.
2. **Transferência 3DS→Switch**: em aberto. Estruturas de ROM diferentes
   (GBAtemp 2018); exige dump + comparar formato de texto Switch
   (ferramentas: Kuriimu2, Switch-Toolbox). Só dá p/ validar com o dump 1.4.0.
3. Conclusão: sem projeto PT-BR pronto p/ Recomp/Switch. Caminho provável = mod
   de texto romfs p/ MHGU Switch (carrega no Recomp e nos emuladores) adaptado
   do Dodogama ou feito do zero sobre o EN oficial.

## Monoblos — veredito
- **MHGU-Definitive-Edition v3.0.0** (GPL, Scrimas): Monoblos com comportamento
  próprio MH4U + arena + gear + texts. 6 quests: HR★7 `Skiff Competition`,
  `The Hero and the Sandy Spear`; G★4 `Bad Hair Day: Monoblos`; Vila★10 as 3.
- **NÃO roda no Recomp**: é exefs (módulo subsdk1 Switch + patch IPS) + romfs
  via layeredFS. IPS/subswitch não aplicam no binário recompilado em C.
  Alvos suportados: Ryujinx, yuzu/Eden e forks, Atmosphère (Switch).
- **Caminho real do Monoblos = Trilha 2 via emulador**: dump 1.4.0 + Eden/Ryujinx
  + installer (já staged em `ferramentas/defed/`, SHA256 verificado).
- Bônus estratégico: o roadmap do Definitive Edition cobre quase todos os
  "sem par" da FASE B P3rd — White Monoblos, Pink Rathian, Azure Rathalos,
  Blue Yian Kut-Ku, Purple Gypceros, Red Khezu, Ruby Basarios, Black Diablos,
  Emerald Congalala (+ Ash Kecha, Berserk Tetsucabra, Plum Hermitaur...).
  A Trilha 2 é a casa definitiva desses monstros.

## Staged (só código, sem game files)
- `ferramentas/defed/MHGU-Definitive-Edition-Installer-3.0.0-x86_64.exe` (17 MB, SHA OK)

## Próximo (precisa do usuário)
1. Dump próprio MHGU 1.4.0 (exefs+romfs).
2. Boot Recomp + teste.
3. Eden/Ryujinx + Definitive Edition (Monoblos jogável).
4. Com dump em mãos: avaliar formato de texto Switch p/ plano PT-BR.
