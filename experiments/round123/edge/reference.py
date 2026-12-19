"""Optional regeneration of the compact R108 LL controls."""
from pathlib import Path
import json,hashlib
def reference():
    d=Path('../../round108/localized')
    files={p:d/(p+'.json') for p in ['results','overlap','spread']}
    records={k:json.loads(v.read_text())['rows'] for k,v in files.items()}
    out=dict(upstream={k:hashlib.sha256(v.read_bytes()).hexdigest() for k,v in files.items()},rows=[])
    for i in [0,4,8]:
        r,o,s=[records[k][i] for k in files]
        c=r['case']
        assert c['target']==0 and c['pair']=='LL'
        comp=[]
        for a,b,z in zip(r['components'],o['components'],s['components']):
            u=dict(r=a['r'],energy=z['energy'],source=z['density'],omega=a['pred']['omega'],matched_phase=b['phase']['measured'][-1],momentum=b['momentum']['measured'][-1])
            for k in ('direct','difference'):u[k]={v:a['values'][k][v] for v in ('phase','bend','x')}
            comp.append(u)
        out['rows'].append(dict(index=i,scale=c['scale'],components=comp))
    return out
if __name__=='__main__':
    obj=reference()
    Path('reference.json').write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
