# Tradução PT-BR — Frontier (plano 21/11, rev. noite)

Servidor no ar sem restart: não mexer no Erupe enquanto o Asazel joga.
Staged ativa sem restart (DB + arquivos); o resto combina com o usuário.

## Superfícies
1. **Quests JSON PT-BR** (`bin/quests/*.json`, IDs 91xx): o server tenta
   `.bin` primeiro e cai no `.json` — quests NOVAS em PT funcionam sem
   tocar nos `.bin` oficiais. Oficiais em PT = fase 2 (recriar o `.bin`
   como `.json` com mesmo ID + remover/renomear o `.bin`).
2. **LoginNotices PT-BR** (`config.json`): banner de boas-vindas no login.
   Exige restart — aplicar junto com o usuário.
3. **Cliente `dat/*.txb`**: container próprio (tabela de offsets + strings
   Shift-JIS + PNGs embutidos — `order.txb` tem PNG logo no início).
   Fase 3: parser PowerShell (contagem+offsets, decode 932) piloto no
   `order.txb` (balcão de quests) antes de prometer o resto.
4. **Idioma do servidor**: Erupe só tem `en/jp/fr/zh` (`!lang`). PT-BR via
   servidor = trocar as strings EN (piloto) — sem `!lang pt`.

## Convenções (herdadas do P3rd + Frontier)
- Monstros: nome oficial EN mantido (Rathalos, Lao-Shan Lung, Diablos)
- Wyvern → Serpe (mesma regra do P3rd)
- Sem acento onde a fonte não cobre (testar no jogo; JSON aceita UTF-8,
  o cliente converte p/ Shift-JIS no fio)
- Land/World/Mezeporta mantidos (nomes próprios do Frontier)
- Hunter Navi → Navi do Caçador (só onde couber)

## Lições 21/11 (quest piloto)
- Nome do arquivo TEM que seguir `[ID5][d/n][estação]`:
  `09101d0.json` (loadQuestFile procura `quests/%05dd0`). Nome livre
  (`9101-*.json`) é ignorado silenciosamente.
- Quests custom aparecem no **quadro de eventos** (DB `event_quests`),
  NUNCA na busca da guilda (lista estática do cliente).
- Padrão doc: `INSERT INTO event_quests (max_players, quest_type,
  quest_id, mark) VALUES (4, 28, <id>, 2);`
- `quest_type` = aba do quadro (wiki Enumerations): 28=G Event,
  25=Hunting Training, 18=HR Event, 9=SpecialTool (exige campanha!),
  46/47/48=Diva. Para novato HR1: **25**.
- `mark`: 0=nada, 1=recomendada, 2=nova.

## Piloto staged (21/11 noite)
- `bin/quests/09101d0.json` — Treino de Caca PT (ida 9101)
- `bin/quests/09102d0.json` — Treino de Entrega PT (id 9102)
- Linhas `event_quests` 288/289, tipo 25, mark 2 (usuário confere depois)
- Notices PT no `config.json` (pendente restart)

## Fila
1. Usuário confere 9101/9102 no quadro de eventos
2. Tutorial Hunter Navi em PT (fase 2)
3. Lao-Shan Lung em PT (fase 2: recriar `.bin` do Lao como `.json`)
4. Parser `order.txb` (fase 3)
