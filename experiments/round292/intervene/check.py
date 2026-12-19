import json
from pathlib import Path
z=json.loads(Path('results.json').read_text())
old=json.loads(Path('original_results.json').read_text())['rows']
assert len(z)==6
for x in z:
    b=z[0 if x['source']==1 else 2]
    pred=x['pred']-b['pred']
    obs=x['end']-b['end']
    print(x['i'],'within',x['err']<.005,'direction', 'n/a' if abs(pred)<.005 else pred*obs>0,'excluding-mean',x['end']-x['zero'])
orig1=old[1]['observed'][-1]/z[0]['ref']
orig2=old[2]['observed'][-1]/z[1]['ref']
print('original references',orig1,orig2)
print('reversal',z[1]['end']*orig2<0,'cancel phase',abs(z[2]['end'])<.005,'repeat',abs(orig1-z[5]['end'])<.001)
th=max(1e-10,20*old[3]['measured'])
for x in z:
    base=z[0 if x['source']==1 else 2]
    change=x['end']-base['end']
    floor=th*x['initial']/x['ref']
    print(x['i'],'nominal scaled floor',floor,'change vs zero',change,'larger than two such floors',abs(change)>2*floor)
