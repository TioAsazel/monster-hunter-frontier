# triagem .txb do cliente: PNGs x regioes de texto cp932
import os, struct, re

DAT = r'E:\Hydrajogos\monster-hunter-xx\MHF-Client\dat'
out = []
for f in sorted(os.listdir(DAT)):
    if not f.endswith('.txb'):
        continue
    p = os.path.join(DAT, f)
    b = open(p, 'rb').read()
    npng = b.count(b'\x89PNG\r\n\x1a\n')
    # runs cp932 >= 10 chars fora de IDAT? aproximacao: conta runs totais
    runs, jpruns = 0, 0
    for m in re.finditer(rb'[\x20-\x7e\x81-\x9f\xe0-\xfc]{10,}', b):
        try:
            s = m.group(0).decode('cp932')
        except Exception:
            continue
        if len(s.strip()) < 10:
            continue
        runs += 1
        if any('\u3040' <= c <= '\u9fff' or '\uff00' <= c <= '\uffef' for c in s):
            jpruns += 1
    out.append('%s %dKB pngs=%d runs=%d jp-runs=%d' % (f, len(b) // 1024, npng, runs, jpruns))
open(r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\txb-triagem.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('\n'.join(out))
