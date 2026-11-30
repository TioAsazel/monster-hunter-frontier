# traduz fragmentos JP do briefing Lao 6002 (6 variantes) via qpatch (seguro p/ JPK)
import sys, os, shutil
sys.path.insert(0, r'C:\Users\Charles\AppData\Local\Temp\opencode')
from mhf_jpk import unpack_simple
from qpatch import read_texts, patch_quest, verify

BIN = r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\Monster-Hunter-Frontier-1-click-setup-main\bin\quests'
BK = r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\bin-quests-backup-briefing-20261126'
os.makedirs(BK, exist_ok=True)

REPS = [
    ('\u9f8d\u85ac\u77f3\uff11\u500b\u306e\u7d0d\u54c1', 'Entrega: 1 Erva Dragao'),
    ('\u5831\u916c\u91d1\u30bc\u30ed', 'Recompensa zero'),
    ('\u62e0\u70b9\u306e\u8010\u4e45\u5024\u30bc\u30ed', 'Base destruida'),
    ('\u4f1d\u8aac de Artesao', 'Lenda de Artesao'),
]

ok = 0
for v in ['d0', 'd1', 'd2', 'n0', 'n1', 'n2']:
    f = '06002%s.bin' % v
    p = os.path.join(BIN, f)
    shutil.copyfile(p, os.path.join(BK, f))
    _, _, t = read_texts(unpack_simple(open(p, 'rb').read()))
    new = {}
    nrep = 0
    for k in ['subA', 'fail', 'contractor', 'desc']:
        s = t.get(k, '')
        for a, b in REPS:
            if a in s:
                nrep += s.count(a)
                s = s.replace(a, b)
        new[k] = s
    assert nrep >= 4, '%s: fragmentos JP nao encontrados (%d)' % (f, nrep)
    # checa se sobrou JP (hiragana/katakana/kanji/CJK)
    left = [c for v2 in new.values() for c in v2 if '\u3040' <= c <= '\u9fff' or '\uff00' <= c <= '\uffef']
    patch_quest(p, new, p)
    assert verify(p, new), f
    print('%s OK (jp-restante:%d)' % (f, len(left)))
    ok += 1
print('PATCHES:', ok)
