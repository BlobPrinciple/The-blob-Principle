"""Contre-audit X-41 : les citations entre guillemets de la section 431 sont-elles des sous-chaines exactes du master V346 ?"""
import re, sys, unicodedata
carnet, master = sys.argv[1], sys.argv[2]
T = open(carnet, encoding='utf-8').read()
s431 = T[T.index('## 431.'):T.index('## 432.')]
M = open(master, encoding='utf-8').read()
norm = lambda x: re.sub(r'\s+', ' ', unicodedata.normalize('NFC', x)).strip()
Mn = norm(M)
Mn2 = Mn.replace('’', "'")
Q = re.findall(r'«\s*(.*?)\s*»', s431, flags=re.S)
print('citations :', len(Q))
for q in Q:
    qn = norm(q)
    ok = qn in Mn
    ok2 = qn.replace('’', "'") in Mn2
    pos = Mn.find(qn)
    print(('EXACTE ' if ok else ('APOSTROPHE ' if ok2 else 'ABSENTE ')) + repr(qn[:110]))
