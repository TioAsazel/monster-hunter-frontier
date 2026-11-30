# extrator de texto .txb com mascara de PNGs (soma de verificacao real do piloto)
import struct, re, sys

def png_spans(b):
    spans = []
    i = 0
    while True:
        i = b.find(b'\x89PNG\r\n\x1a\n', i)
        if i < 0:
            break
        j = i + 8
        try:
            while j + 8 <= len(b):
                ln = struct.unpack('>I', b[j:j + 4])[0]
                typ = b[j + 4:j + 8]
                j += 12 + ln
                if typ == b'IEND' or ln > len(b):
                    break
        except Exception:
            break
        spans.append((i, min(j, len(b))))
        i = j
    return spans

def masked(b, spans):
    m = bytearray(b)
    for a, z in spans:
        for k in range(a, z):
            m[k] = 0x00
    return bytes(m)

def runs_of(b):
    out = []
    for m in re.finditer(rb'(?:[\x20-\x7e]|[\x81-\x9f\xe0-\xfc][\x40-\x7e\x80-\xfc]){6,}', b):
        try:
            s = m.group(0).decode('cp932')
        except Exception:
            continue
        if len(s.strip()) >= 6:
            out.append((m.start(), s))
    return out

if __name__ == '__main__':
    f = sys.argv[1] if len(sys.argv) > 1 else r'E:\Hydrajogos\monster-hunter-xx\MHF-Client\dat\kunren.txb'
    b = open(f, 'rb').read()
    spans = png_spans(b)
    mb = masked(b, spans)
    runs = runs_of(mb)
    jp = [(o, s) for o, s in runs if any('\u3040' <= c <= '\u9fff' or '\uff00' <= c <= '\uffef' for c in s)]
    rep = ['FILE: %s (%d bytes, %d PNGs)' % (f, len(b), len(spans))]
    rep.append('runs=%d jp=%d' % (len(runs), len(jp)))
    for o, s in jp[:60]:
        rep.append('%d | %s' % (o, s[:80]))
    import os
    open(os.path.join(r'E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier',
                      'txb-' + os.path.basename(f) + '.txt'), 'w', encoding='utf-8').write('\n'.join(rep))
    print('\n'.join(rep[:12]))
    print('... salvos %d jp' % len(jp))
