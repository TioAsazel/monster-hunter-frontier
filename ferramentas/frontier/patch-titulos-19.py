# encurta titulos das 19 quests (111 arquivos) via qpatch (literals-only = JPK sempre valido)
import sys, os, re
sys.path.insert(0, r'C:\Users\Charles\AppData\Local\Temp\opencode')
from mhf_jpk import unpack_simple
from qpatch import read_texts, patch_quest, verify

BIN = r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\Monster-Hunter-Frontier-1-click-setup-main\bin\quests'
fails = []
rawf = open(os.environ['TEMP'] + r'\jpk-falhas.txt', 'rb').read()
txtf = rawf.decode('utf-16') if b'\x00' in rawf else rawf.decode('utf-8', errors='replace')
for line in txtf.splitlines():
    m = re.match(r'FALHA:\s+(\S+)', line)
    if m:
        fails.append(m.group(1))
fails = sorted(set(fails))
print('arquivos: %d' % len(fails))
n = 0
for f in fails:
    p = os.path.join(BIN, f)
    _, _, t = read_texts(unpack_simple(open(p, 'rb').read()))
    title = t.get('title', '')
    short = re.sub(r'^\[[^\]]*\]\s*', '', title)
    if short == title or len(short) == 0:
        print('PULADO (sem prefixo): %s :: %s' % (f, title[:50]))
        continue
    patch_quest(p, {'title': short}, p)
    assert verify(p, {'title': short}), f
    n += 1
print('TITULOS-ENCURTADOS:', n)
