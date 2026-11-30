# Remapeia slots de gamepad (keydata 0 e 1) de bits PS4 para bits Xbox-XInput.
# oeste 0x01->0x04 | sul 0x02->0x01 | leste 0x04->0x02 | norte 0x08=0x08
# LC/Back 0x2000->0x0100 | resto inalterado. Opera em BYTES (Shift-JIS intacto).
import re, shutil

p = r'E:\Hydrajogos\monster-hunter-xx\MHF-Client\keyconfig.cfg'
shutil.copyfile(p, p + '.bak-mapeamento-20261126')

def remap(v):
    lo = v & 0x0F
    rest = v & ~(0x0F | 0x2000)
    out = ((lo & 1) << 2) | ((lo & 2) >> 1) | ((lo & 4) >> 1) | (lo & 8)
    out |= rest
    if v & 0x2000:
        out |= 0x100
    return out

raw = open(p, 'rb').read()
pat = re.compile(rb'(<action id="\d+" name="[^"]*">\r\n)(\t\t\t<keydata key="0x[0-9A-Fa-f]+" subkey="0x[0-9A-Fa-f]+">\r\n)(\t\t\t<keydata key="0x[0-9A-Fa-f]+" subkey="0x[0-9A-Fa-f]+">\r\n)')

def sub_kd(m):
    txt = m.group(0)
    vals = re.findall(rb'0x[0-9A-Fa-f]+', txt)
    assert len(vals) == 4, vals
    repl = [b'0x%08X' % remap(int(v, 16)) for v in vals]
    out = txt
    for old, new in zip(vals, repl):
        out = out.replace(old, new, 1)
    return out

new_raw, n = pat.subn(sub_kd, raw)
open(p, 'wb').write(new_raw)
print('ACOES-REMAPEADAS:', n)

# conferencia rapida: conta ocorrencias de binds tipicos nos slots pad
print('amostra Falar/Caixa:', re.findall(rb'<action id="16" name="[^"]*">\r\n\t\t\t<keydata key="0x[0-9A-Fa-f]+"', new_raw)[:2])
