# Lista categorias e acoes do keyconfig.cfg com os binds atuais de gamepad (keydata 0 e 1)
import re, sys

p = r'E:\Hydrajogos\monster-hunter-xx\MHF-Client\keyconfig.cfg'
t = open(p, encoding='utf-8', errors='replace').read()
out = open(r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\keymap.txt', 'w', encoding='utf-8')

blocks = re.split(r'(?=<category )', t)
ncat = 0
for b in blocks[1:]:
    m = re.match(r'<category id="(\d+)" name="([^"]+)">', b)
    if not m:
        continue
    ncat += 1
    out.write('=== cat %s : %s ===\n' % (m.group(1), m.group(2)))
    for am in re.finditer(r'<action id="(\d+)" name="([^"]+)">((?:\s*<keydata[^>]*>)+)', b):
        aid, aname, keys = am.groups()
        kv = re.findall(r'keydata key="(0x[0-9A-Fa-f]+)" subkey="(0x[0-9A-Fa-f]+)"', keys)
        g0 = kv[0] if len(kv) > 0 else ('?', '?')
        g1 = kv[1] if len(kv) > 1 else ('?', '?')
        kb = kv[2] if len(kv) > 2 else ('?', '?')
        out.write('  act %-3s %-24s pad0=%s/%s pad1=%s/%s kb=%s/%s\n' % (
            aid, aname, g0[0], g0[1], g1[0], g1[1], kb[0], kb[1]))
out.write('CATEGORIAS:%d\n' % ncat)
out.close()
print('OK -> keymap.txt')
