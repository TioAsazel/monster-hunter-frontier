# traduz briefing Lao 6002 (todas as variantes) + lista quests Fatalis/Lao p/ checar JP
import sys
sys.path.insert(0, r'C:\Users\Charles\AppData\Local\Temp\opencode')
from mhf_jpk import unpack_simple
from qpatch import read_texts, patch_quest, verify
import os

BIN = r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\Monster-Hunter-Frontier-1-click-setup-main\bin\quests'
out = []

# 1) Lao 6002: mostra campos de cada variante p/ patch cirurgico
for v in ['d0', 'd1', 'd2', 'n0', 'n1', 'n2']:
    f = '06002%s.bin' % v
    p = os.path.join(BIN, f)
    if not os.path.exists(p):
        out.append('%s AUSENTE' % f)
        continue
    _, _, t = read_texts(unpack_simple(open(p, 'rb').read()))
    out.append('=' * 15 + ' ' + f)
    for k in ['subA', 'fail', 'contractor', 'desc']:
        out.append('[%s] %s' % (k, t.get(k, '')))

open(r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\briefing-lao-variantes.txt', 'w', encoding='utf-8').write('\n'.join(out))

# 2) acha quests de Fatalis e Lao entre os IDs de evento
import subprocess
r = subprocess.run([r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\pgsql\pgsql\bin\psql.exe',
                    '-h', 'localhost', '-U', 'postgres', '-d', 'erupe', '-t', '-A',
                    '-c', 'SELECT DISTINCT quest_id FROM event_quests ORDER BY quest_id;'],
                   capture_output=True, text=True)
ids = [x.strip() for x in r.stdout.splitlines() if x.strip().isdigit()]
hits = []
for qid in ids:
    base = '%05d' % int(qid)
    for v in ['d0', 'n0']:
        p = os.path.join(BIN, base + v + '.bin')
        if not os.path.exists(p):
            continue
        try:
            _, _, t = read_texts(unpack_simple(open(p, 'rb').read()))
        except Exception:
            continue
        blob = ' '.join(t.values())
        lo = blob.lower()
        if 'fatalis' in lo or 'lao' in lo:
            hits.append((qid, v, t.get('title', '')[:70]))
        break
o2 = ['%s %s :: %s' % h for h in hits]
open(r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\quests-lao-fatalis.txt', 'w', encoding='utf-8').write('\n'.join(o2))
print('variantes: %d linhas | lao/fatalis: %d quests' % (len(out), len(o2)))
