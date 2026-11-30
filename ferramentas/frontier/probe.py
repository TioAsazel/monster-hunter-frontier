# probe estrutura
raw = open(r'E:\Hydrajogos\monster-hunter-xx\MHF-Client\keyconfig.cfg', 'rb').read()
print('fecha-action:', raw.count(b'</action>'), 'abre-action:', raw.count(b'<action '))
i = raw.find(b'Andar Frente')
print(repr(raw[i:i+120]))
j = raw.find(b'Andar Tras')
seg = raw[i:j]
print('---entre 2 actions---')
print(repr(seg[-160:]))
