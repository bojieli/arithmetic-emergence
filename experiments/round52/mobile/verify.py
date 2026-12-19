import json,math
from pathlib import Path
out=json.load(open('results.json'))
g=[1.,.483223994571686,.1348099941782089,.1348099941782089,.483223994571686]
lam=1.0335520108566278
residual=max(abs((4-2*math.cos(math.tau*i/5)-lam)*g[i]-g[(i-1)%5]-g[(i+1)%5]) for i in range(5))
assert residual<1e-14
rows=[]
for stage in ('large','half'):
    for a,b in zip(out['primary'][:3],out[stage]):
        assert a['d']==b['d']
        row=dict(axis=a['d'],stage=stage,core_change=abs(a['track']-b['track']))
        for field in ('speed','P','tag','carrier'):
            row[field]=max(abs(x[field]-y[field]) for x,y in zip(a['samples'],b['samples']))
        rows.append(row)
        print(row)
Path('checks.json').write_text(json.dumps(dict(ground_residual=residual,matched_changes=rows),indent=2)+'\n')
lines=['# Full detector outcomes','','Each entry combines two signs, and both must pass. Rates show the positive sign. The final two columns give the worst signed margin across the positive and negative inputs under the two readers. A dash indicates that the nominal launch is supercritical for the short-only control.','', '| Stage | Graph | Direction | Median contrast share | Mobile bit | Distinct clock | Predicted rate | Carrier | Tag | Fixed | Frequency |','|---|---|---|---:|---|---|---:|---:|---:|---:|---:|']
for stage in ('primary','heldout','half','large','late'):
    for row in out[stage]:
        a=row['samples'][0]
        fields=[stage,('Arithmetic','Short','Flat, same','Flat, ordinary')[row['g']],('W','X','Diagonal')[row['d']],round(row['track'],5),row['mobile'],row['clock'],round(a['P'],6) if a['P'] else '–',round(a['carrier'],6),round(a['tag'],6)]+[round(min(x[name]['minimum'] for x in row['samples']),5) for name in ('fixed','frequency')]
        lines.append('| '+' | '.join(map(str,fields))+' |')
Path('outcomes.md').write_text('\n'.join(lines)+'\n')
