# Validador rapido de NSP: diz em segundos se o ticket e valido (VAL/DO) ou dummy.
# Uso: python Testar-NSP-MHGU.py <arquivo.nsp>
# Em caso VALIDO, a titlekey e anexada a title.keys (sem duplicar).
import sys, struct, re
from Crypto.Cipher import AES

BASE = 'E:/Hydrajogos/monster-hunter-xx/ferramentas/hactool'
KEYS = BASE + '/prod.keys'
TKEYS = BASE + '/title.keys'

def load_keys(path):
    txt = open(path).read().replace('\r', ' ')
    vals = {}
    for m in re.finditer(r'^([A-Za-z0-9_]+)\s*=\s*([0-9a-fA-F \t]+?)(?=\n[A-Za-z0-9_]+\s*=|\Z)', txt, re.M):
        vals[m.group(1)] = re.sub(r'\s+', '', m.group(2))
    return vals

def gf_alpha(t):
    c = (t >> 127) & 1
    t = ((t << 1) & ((1 << 128) - 1))
    return t ^ 0x87 if c else t

def xts_decrypt(k1, k2, sector, data):
    d1 = AES.new(k1, AES.MODE_ECB)
    e2 = AES.new(k2, AES.MODE_ECB)
    T = int.from_bytes(e2.encrypt(sector.to_bytes(16, 'big')), 'little')
    out = bytearray()
    for j in range(len(data) // 16):
        Tj = T.to_bytes(16, 'little')
        blk = data[j * 16:(j + 1) * 16]
        x = bytes(a ^ b for a, b in zip(blk, Tj))
        y = d1.decrypt(x)
        out += bytes(a ^ b for a, b in zip(y, Tj))
        T = gf_alpha(T)
    return bytes(out)

def main(nsp):
    keys = load_keys(KEYS)
    hk = bytes.fromhex(keys['header_key'])
    f = open(nsp, 'rb')
    assert f.read(4) == b'PFS0', 'nao e NSP/PFS0'
    n, stb = struct.unpack('<II', f.read(8))
    f.read(4)
    entries = []
    for _ in range(n):
        off, size, noff, _ = struct.unpack('<QQII', f.read(24))
        entries.append((off, size))
    nbase = 0x10 + n * 24
    f.seek(nbase)
    names = f.read(stb).split(b'\0')
    data = nbase + stb
    files = {}
    for (off, size), nm in zip(entries, names):
        if nm:
            files[nm.decode()] = (data + off, size)
    tikname = [k for k in files if k.endswith('.tik')][0]
    ncaname = max([k for k in files if k.endswith('.nca')], key=lambda k: files[k][1])
    toff, _ = files[tikname]
    f.seek(toff)
    tik = f.read(0x2C0)
    rights = tik[0x2A0:0x2B0].hex()
    noff, nsize = files[ncaname]
    f.seek(noff)
    hdr_enc = f.read(0x400)
    hdr = xts_decrypt(hk[:16], hk[16:32], 0, hdr_enc[:0x200]) + xts_decrypt(hk[:16], hk[16:32], 1, hdr_enc[0x200:0x400])
    m = hdr.find(b'NCA3')
    if m < 0:
        print('FALHA: header nao abre (header_key?)')
        return 2
    # acha tabela de secoes: procura CTRs (16B) e offsets de midia proximos
    # secao 0 = ExeFS/PFS0: acha 'PFS0' nao serve (cifrado). usa heuristica:
    # entradas de 8B (start,end u32 em unidades 0x200) aparecem antes dos CTRs.
    # estrategia: para cada par (start,end) plausivel, testa decrypt do bloco.
    src = bytes.fromhex(keys['titlekek_source'])
    mks = [(i, keys.get('master_key_%02x' % i)) for i in range(20)]
    mks = [(i, bytes.fromhex(v)) for i, v in mks if v]
    # candidatos a (sec_offset, ctr): varre header por valores coerentes
    cands = set()
    for i in range(0, 0x400 - 16):
        ctr = hdr[i:i + 16]
        if ctr[:4] == b'\x00\x00\x00\x01' or ctr[:4] == b'\x00\x00\x00\x02':
            cands.add((i, ctr))
    tested = 0
    for _, ctr in sorted(cands):
        secoff_units = int.from_bytes(ctr[8:16], 'big')
        secoff = secoff_units * 0x10  # baixo do CTR = offset em blocos 0x10
        # o offset real da secao: ultimos 8B do CTR sao o offset em blocos; valida:
        if secoff >= nsize or secoff % 0x200 != 0:
            continue
        f.seek(noff + secoff)
        ct = f.read(16)
        c0 = int.from_bytes(ctr, 'big')
        for i, mk in mks:
            titlekek = AES.new(mk, AES.MODE_ECB).encrypt(src)
            for to in (0x180,):
                tk = AES.new(titlekek, AES.MODE_ECB).decrypt(tik[to:to + 16])
                ks = AES.new(tk, AES.MODE_ECB).encrypt(c0.to_bytes(16, 'big'))
                pt = bytes(a ^ b for a, b in zip(ct, ks))
                tested += 1
                if pt[:4] == b'PFS0':
                    line = '%s = %s' % (rights.upper(), tk.hex())
                    cur = open(TKEYS).read()
                    if rights.upper() not in cur:
                        open(TKEYS, 'a').write(line + chr(10))
                    print('VALIDO rights=%s mk=%02x key=%s' % (rights.upper(), i, tk.hex()))
                    print('titlekey gravada em title.keys')
                    return 0
    print('DUMMY rights=%s (testes=%d, nenhum abriu PFS0)' % (rights.upper(), tested))
    return 1

sys.exit(main(sys.argv[1]))
