# Validador JPK das quests do Frontier (port de common/decryption/jpk.go do Erupe).
# Uso: python Validar-Quests-JPK.py [pasta-quests]
# Retorna os arquivos .bin que FALHAM na descompressao (corrompidos).
import os, struct, sys

class BF:
    def __init__(self, data):
        self.d = data
        self.i = 0
    def u8(self):
        if self.i >= len(self.d):
            raise IndexError("read-past-end")
        v = self.d[self.i]
        self.i += 1
        return v
    def u16(self):
        return self.u8() | (self.u8() << 8)
    def u32(self):
        return self.u8() | (self.u8() << 8) | (self.u8() << 16) | (self.u8() << 24)
    def i32(self):
        v = self.u32()
        return v - 0x100000000 if v >= 0x80000000 else v
    def i16(self):
        v = self.u16()
        return v - 0x10000 if v >= 0x8000 else v
    def seek(self, pos):
        if pos < 0 or pos > len(self.d):
            raise IndexError("seek-out-of-range")
        self.i = pos

class JPK:
    def __init__(self):
        self.shift = 0
        self.flag = 0
    def bit(self, bf):
        self.shift -= 1
        if self.shift < 0:
            self.shift = 7
            self.flag = bf.u8()
        return (self.flag >> self.shift) & 1
    @staticmethod
    def copy(out, off, ln, idx):
        for _ in range(ln):
            src = idx[0] - off - 1
            if src < 0 or idx[0] >= len(out):
                raise IndexError("jpkcopy-out-of-range src=%d dst=%d" % (src, idx[0]))
            out[idx[0]] = out[src]
            idx[0] += 1
    def decode3(self, bf, out):
        idx = [0]
        n = len(out)
        while bf.i < len(bf.d) and idx[0] < n:
            if self.bit(bf) == 0:
                if idx[0] >= n:
                    raise IndexError("literal-overflow")
                out[idx[0]] = bf.u8()
                idx[0] += 1
                continue
            if self.bit(bf) == 0:
                ln = (self.bit(bf) << 1) | self.bit(bf)
                off = bf.u8()
                self.copy(out, off, ln + 3, idx)
                continue
            hi = bf.u8()
            lo = bf.u8()
            ln = (hi & 0xE0) >> 5
            off = ((hi & 0x1F) << 8) | lo
            if ln != 0:
                self.copy(out, off, ln + 2, idx)
                continue
            if self.bit(bf) == 0:
                ln = (self.bit(bf) << 3) | (self.bit(bf) << 2) | (self.bit(bf) << 1) | self.bit(bf)
                self.copy(out, off, ln + 2 + 8, idx)
                continue
            temp = bf.u8()
            if temp == 0xFF:
                for _ in range(off + 0x1B):
                    if idx[0] >= n:
                        raise IndexError("rawcopy-overflow")
                    out[idx[0]] = bf.u8()
                    idx[0] += 1
            else:
                self.copy(out, off, temp + 0x1A, idx)

def unpack(data):
    if len(data) < 8:
        return data
    bf = BF(data)
    if bf.u32() != 0x1A524B4A:
        return data
    bf.i += 2
    typ = bf.u16()
    if typ == 3:
        start = bf.i32()
        size = bf.i32()
        if size < 0 or size > 10_000_000:
            raise ValueError("bad-outsize %d" % size)
        out = bytearray(size)
        bf.seek(start)
        JPK().decode3(bf, out)
        return bytes(out)
    if typ == 4:
        raise ValueError("type4-HFI-nao-suportado-neste-validador")
    return data

def main():
    qdir = sys.argv[1] if len(sys.argv) > 1 else r"E:\Hydrajogos\monster-hunter-xx\ferramentas\frontier\Monster-Hunter-Frontier-1-click-setup-main\bin\quests"
    only = None
    if len(sys.argv) > 2:
        raw = open(sys.argv[2], "rb").read()
        try:
            txt = raw.decode("utf-16") if b"\x00" in raw else raw.decode("utf-8")
        except Exception:
            txt = raw.decode("utf-8", errors="replace")
        only = set(x.strip().zfill(5) for x in txt.split() if x.strip().isdigit())
    bad, ok, plain = [], 0, 0
    files = sorted(f for f in os.listdir(qdir) if f.endswith(".bin"))
    if only is not None:
        files = [f for f in files if f[:5] in only]
    print("VALIDANDO:%d" % len(files), flush=True)
    for f in files:
        p = os.path.join(qdir, f)
        with open(p, "rb") as fh:
            data = fh.read()
        try:
            if len(data) >= 4 and struct.unpack("<I", data[:4])[0] == 0x1A524B4A:
                unpack(data)
                ok += 1
            else:
                plain += 1
        except Exception as e:
            bad.append((f, str(e)))
    print("TOTAL:%d OK:%d SEM-CABECALHO-JKR:%d FALHAS:%d" % (len(files), ok, plain, len(bad)))
    for f, e in bad:
        print("FALHA: %s (%s)" % (f, e))

if __name__ == "__main__":
    main()
