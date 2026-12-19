import json,math
from pathlib import Path
from run import read,args,times,AB
data=json.load(open('results.json'))
assert len(data['runs'])==288 and len(data['verdicts'])==6
assert max(data['replay_error'].values())<1e-10
rows=[];bounds=[]
for d in range(3):
    for no in (0,1):
        z=read(Path(('blank' if no else 'wave')+str(d)+'.txt'),d,no)
        o=args(d,no)[1]
        for t in (100,120):
            i=times.index(t)*24
            values=[];right=[]
            for (a,b,k),q in z.items():
                if not q[i+1]:continue
                f=q[i+16]/q[i+1]
                values.append(f)
                if k==(o+a)*b%5:right.append(f)
            bounds.append(dict(axis=d,blank=no,tick=t,max_fraction=max(values),max_on_initial_product_channel=max(right),min_on_initial_product_channel=min(right),channels=len(values)))
Path('individual.json').write_text(json.dumps(bounds,indent=2)+'\n')
print('max single',max(x['max_fraction'] for x in bounds if not x['blank']),'max true',max(x['max_on_initial_product_channel'] for x in bounds if not x['blank']))
lines=['# Spatial measurements by time and detector','', 'Each correct count is out of 25. The share column pools the square of the connected field across all 125 combinations of a, b and probe k before dividing the detector sum by the whole-grid sum. The internal fraction is the share of that detector sum after removing the residue mean. Distances are in physical units.','', '| Direction | Blank | Elapsed | Detector | Distance | Share | Squared magnitude | Internal fraction | Absolute | L² | Signed |','|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|']
for z in data['runs']:
    v=[('W','X','Diagonal')[z['axis']],bool(z['blank']),z['tick']/5,z['name'],round(z['travel'],3),f"{z['share']:.7g}",f"{z['square']:.7g}",f"{z['internal_fraction']:.5f}" if z['internal_fraction'] is not None else '–',z['absolute']['correct'],z['l2']['correct'],z['signed']['correct']]
    lines.append('| '+' | '.join(map(str,v))+' |')
Path('outcomes.md').write_text('\n'.join(lines)+'\n')
