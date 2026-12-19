from pathlib import Path
import csv,math,json
D=Path(__file__).resolve().parent
rows=list(csv.DictReader(open(D/'memory.csv')))
assert len(rows)==172
def prob(n,delta):
    return math.cos(math.pi*delta/2)**(4*n)
for r in rows:
    if r['mode']=='2' and set(r['word'])=={'p'} and int(r['N'])==256:
        target=prob(len(r['word']),float(r['T'])*2/math.pi-1)
        if int(r['peak'])==len(r['word']):assert abs(target-float(r['peak_prob']))<1e-7
        else:assert target<=float(r['peak_prob'])+1e-7
print('timing tolerances',[(n,2/math.pi*math.acos(.99**(1/(4*n)))) for n in [1,32,1000]])
print('32-step success',[(d,prob(32,d)) for d in [.01,.03,.05,.1]])
r=list(csv.DictReader(open(D/'coordinate_composition.csv')))
assert len(r)==24
assert all(abs(float(x[k])-float(x['multiplicative']))<.1 for x in r for k in ['QAB','QBA'])
print('Controls checked')
