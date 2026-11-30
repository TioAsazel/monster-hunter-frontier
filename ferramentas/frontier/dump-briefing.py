# despeja os 8 campos de quests p/ arquivo utf-8
import sys
sys.path.insert(0, r'C:\Users\Charles\AppData\Local\Temp\opencode')
from mhf_jpk import unpack_simple
from qpatch import read_texts
out = []
for f in ['06002d0.bin', '15020d0.bin']:
    p = r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\Monster-Hunter-Frontier-1-click-setup-main\bin\quests\\' + f
    dec = unpack_simple(open(p, 'rb').read())
    _, _, t = read_texts(dec)
    out.append('=' * 20 + ' ' + f)
    for k, v in t.items():
        out.append('---%s (%d chars)---' % (k, len(v)))
        out.append(v)
open(r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\briefing-lao-fatalis.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('OK')
