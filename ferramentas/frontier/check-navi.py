# checa JP restante nos runs extras das quests tutorial 1-20 (todas variantes d0)
import sys, re
sys.path.insert(0, r'C:\Users\Charles\AppData\Local\Temp\opencode')
from mhf_jpk import unpack_simple
from qpatch import read_texts
import os
BIN = r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\Monster-Hunter-Frontier-1-click-setup-main\bin\quests'
def has_jp(s):
    return any('\u3040' <= c <= '\u9fff' or '\uff00' <= c <= '\uffef' for c in s)
out = []
for q in range(1, 21):
    f = '%05dd0.bin' % q
    p = os.path.join(BIN, f)
    if not os.path.exists(p):
        out.append('%s AUSENTE' % f)
        continue
    dec = unpack_simple(open(p, 'rb').read())
    runs = []
    for m in re.finditer(rb'[\x20-\x7e\x81-\x9f\xe0-\xfc]{6,}', dec):
        try:
            s = m.group(0).decode('cp932')
            if len(s.strip()) >= 6:
                runs.append(s)
        except Exception:
            pass
    jp = [s for s in runs if has_jp(s)]
    out.append('%s runs=%d JP=%d %s' % (f, len(runs), len(jp), '|'.join(j[:40] for j in jp[:3])))
open(r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\navi-check.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('OK')
