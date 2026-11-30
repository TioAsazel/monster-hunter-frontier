# piloto order.txb: tabela de offsets + strings cp932 + PNGs embutidos
import struct

p = r'E:\Hydrajogos\monster-hunter-xx\MHF-Client\dat\order.txb'
b = open(p, 'rb').read()
out = ['SIZE: %d' % len(b)]
n = struct.unpack_from('<I', b, 0)[0]
out.append('count campo[0]: %d' % n)
tab = struct.unpack_from('<%dI' % 8, b, 4)
out.append('tabela[4:36]: %s' % (list(tab),))
for i, off in enumerate(tab):
    if off >= len(b):
        out.append('off[%d]=%d FORA' % (i, off))
        continue
    seg = b[off:off + 32]
    out.append('off[%d]=%d : %s | ascii=%r' % (i, off, seg.hex(' '), seg[:24]))
# tenta extrair strings cp932 longas fora das areas PNG
pngs = []
i = 0
while True:
    i = b.find(b'\x89PNG\r\n\x1a\n', i)
    if i < 0:
        break
    pngs.append(i)
    i += 1
out.append('PNGs em: %s' % pngs)
# fim de cada PNG (IEND) p/ delimitar regioes de texto
for pi in pngs:
    e = b.find(b'IEND', pi)
    out.append('PNG@%d termina~%d' % (pi, e + 8 if e > 0 else -1))
open(r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\ordertxb-estrutura.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('\n'.join(out))
