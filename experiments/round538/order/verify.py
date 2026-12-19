import numpy as np,csv
d=list(csv.DictReader(open('paired.csv')))
assert len(d)==1920 and all(int(r['n5'])==int(r['all'])==1 for r in d)
assert sum(r['status']=='single' for r in d)==1920-186-175-2
s=list(csv.DictReader(open('long.csv')))
assert len(s)==48000
for r in s:
    if r['col']=='625' and r['n']=='33':
        if r['mult']=='40':assert r['status']=='invalid'
        else:assert r['status']=='correct'
    if r['status']=='correct':assert float(r['adj'])==1
for kind in ('wave','mixed'):
    for dt in (.0125,.00625):
        a=np.load(f'rev_{kind}_{dt}.npz')
        assert abs(a['start']-a['back'][::-1]).max()<2e-13
print('matched triples, sequence scores and reversed trajectories verified')
