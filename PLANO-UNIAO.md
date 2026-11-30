# Projeto União — plano híbrido (19/11)

Base: **MHXX + Definitive Edition**. Estratégia: **B agora + A em fila + C p/ cercos**.

## Remap de mapas (Opção B — imediato, sem RE)
| Origem | Destino MHGU | Obs |
|---|---|---|
| Misty Peaks | Misty Peaks | nativo |
| Deserted Island (partes terrestres) | Deserted Island | nativo (só terra; trechos sub = Opção A) |
| Tundra | Arctic Ridge | equivalente |
| Vulcão (P3rd/clássico) | Volcanic Hollow | equivalente |
| Deserto (antigo) / Sandy Plains | Dunes | equivalente |
| Pântano (antigo) | Marshlands | equivalente |
| Neve (Snowy Mountains) | Arctic Ridge | equivalente (cume p/ Ukanlos) |
| Floresta & Colinas | Primal Forest | equivalente |
| Selva (antiga) | Deserted Island | praia+mata |
| Grande Floresta | Primal Forest | equivalente |
| Heaven's Mount (Jhen) | Heaven's Mount | nativo |
| Arena (todas) | Arena | nativo |
| Everwood/Sanctuary/Ingle/Vulc.Hollow/Primal/J.Frontier | nativos | — |

## Fila de port (Opção A — fiel, lento)
1. Floresta & Colinas 2. Selva 3. Pântano 4. Vulcão clássico 5. Floresta Inundada (c/ água)
6. Geometria subaquática (Mata Moga, trechos Ilha/Flooded/Tundra) — ver nota motor abaixo
## Cercos (Opção C — arenas contidas)
- Fortaleza/Cidade (Lao, Shen) e Torre (Yama) → arenas portadas (DefEd já prova o formato).

## Política de mecânicas (vale p/ todo conteúdo injetado)
- **Base manda**: motor MHGU aplica Styles (6), Hunter Arts, Prowler, montaria e Palicos em TODAS as quests automaticamente — inclusive monstros antigos.
- **Tabelas por monstro** (obrigatório p/ cada import, mesmo molde DefEd): tolerância de montaria, flinch/partes, thresholds de status, modificadores de fúria. Default = clonar do parente mais próximo (ex.: Monoblos ← Diablos) e ajustar jogando.
- **Mergulho**: SÓ funciona nos mapas d'água portados — e exige o item mais caro do projeto: o motor MHGU **não tem nado** (locomoção/estados de swim não existem). Portar mapas com água sem o swim = áreas secas. Swim no MHGU é mod de engine (código), não de dados.
- **Frenzy/Apex**: escopado ao conteúdo MH4 (não aplicar nos antigos).
- **Hyper**: opcional e barato — tabelas Hyper p/ monstros antigos (endgame extra).
- **Deviants**: só MHGU nativos; versões antigas = design futuro, opcional.
- **G-rank**: toda quest injetada ganha tiers LR/HR/G na estrutura dos quadros MHGU.
- **QoL uniforme**: baú, fazenda, cantina, skills — automático.

## Pipeline por monstro/quest (molde DefEd)
1. Modelo/texturas/anims/sons convertidos (tools + Blender) 2. Tabelas (comportamento, gear, textos PT) 3. Quests nos quadros (vila de origem + hub) 4. Mapa (remap imediato ou port na fila) 5. Teste no jogo ( hunt + CLEAR + MP smoke).

## Bloqueado sem usuário
Dumps próprios: MHGU 1.4.0, MHFU, MH3U, MH4U. Sem eles: sem conversão, sem boot, sem teste.
