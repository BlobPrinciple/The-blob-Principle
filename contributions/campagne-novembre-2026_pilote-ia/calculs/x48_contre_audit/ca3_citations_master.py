# X-48, contre-audit, troisième passage : citations « » contre le texte du master extrait par pdftotext -layout (césures et blancs normalisés).
# Usage : python3 -I ca3_citations_master.py fichier [...] ; le texte extrait du master est lu au chemin écrit plus bas, à adapter.
import re,sys
def norm(s):
    s=s.replace('­','').replace('ﬁ','fi').replace('ﬂ','fl').replace('’',"'")
    s=re.sub(r'-\s*\n\s*','',s)   # césure
    return re.sub(r'\s+',' ',s)
M=norm(open('master.txt').read())
Mnh=M.replace('-','')
for f in sys.argv[1:]:
    t=open(f).read()
    for c in re.findall(r'«\s*(.+?)\s*»',t,flags=re.S):
        n=norm(c)
        if len(n)<12: continue
        ok = n in M or n.replace('-','') in Mnh
        if not ok:
            # essai par fragments
            parts=[p for p in re.split(r'\s(?:Puis|Et)\s',n)]
        print('OK ' if ok else 'ABS', n[:110])
