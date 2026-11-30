# lista todos os runs de texto do .bin decodificado
import sys, re
sys.path.insert(0, r'C:\Users\Charles\AppData\Local\Temp\opencode')
from mhf_jpk import unpack_simple
import os
BIN = r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\Monster-Hunter-Frontier-1-click-setup-main\bin\quests'
dec = unpack_simple(open(os.path.join(BIN, '00001d0.bin'), 'rb').read())
out = ['decoded bytes: %d' % len(dec)]
for m in re.finditer(rb'[\x20-\x7e\x81-\x9f\xe0-\xfc]{6,}', dec):
    try:
        s = m.group(0).decode('cp932')
        if len(s.strip()) >= 6:
            out.append('%d | %s' % (m.start(), s))
    except Exception:
        pass
open(r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\runs-00001.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('runs salvos')
