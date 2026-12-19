from pathlib import Path
import json
z=json.loads(Path('results.json').read_text())
r=z['rows'];assert len(r)==6
peak=lambda x:max(map(abs,x))
th=max(1e-10,20*r[3]['measured'])
print('threshold',th,'prepared ratio',r[0]['observed'][-1]/r[4]['observed'][-1])
for i,p in enumerate(r):
    print(p['group'],'resolved forecast',p['relative']>th,'signed endpoint',p['observed'][-1],'free-relative',p['observed'][-1]/p['initial'])
    if i in (0,1):
        print('primary passes',p['relative']>th and p['measured']>th and p['early']<.1 and p['late']>.8 and p['error']<.1 and p['observed'][-1]>0)
print('doubling passes',14<z['doubling']<18)
print('phase free detuned passes',abs(r[2]['vs_primary'])<.1,r[3]['raw']<1e-8,abs(r[5]['vs_primary'])<.1)
