from pathlib import Path
import json
root=Path(__file__).resolve().parent
data=json.loads((root/'results.json').read_text())
rows=[q for q in data if q['grid']==.005 and len(q['out'])==2]
assert len(rows)==144
tables=[]
def summarize(u,j):
    v=[q['out'][j] for q in u]
    z={k:max(abs(t[k]) for t in v) for k in ('m_proj','c_proj','m_full','c_full','dc','dm','tube','tick','imag')}
    z['anis_error']=max(abs(a['anis']-b['real']) for a,b in zip(u,v))
    return z
for m in (1,2):
    for s in (1,.125):
        for N in (1,.5,.25):
            u=[t for t in rows if (t['m'],t['s'],t['N'])==(m,s,N)]
            info=dict(m=m,s=s,N=N,bare=summarize(u,0),fixed=summarize(u,1))
            tables.append(info)
            print(m,s,N,*['%.4g'%info['bare'][k] for k in ('tick','c_full')],*['%.4g'%info['fixed'][k] for k in ('tick','c_full','c_proj','m_full','m_proj','anis_error','dc')])
def grid(h):
    return [t['out'][1] for t in data if t['m']==t['N']==t['s']==1 and len(t['out'])==2 and t['grid']==h]
grids={h:{k:max(abs(a[k]-b[k]) for a,b in zip(grid(h),grid(h/2))) for k in ('real','m_proj','c_full','m_full')} for h in (.01,.005)}
extended=[t for t in data if len(t['out'])>2]
print(grids)
for t in extended:
    print(t['out'][-1])
print(max(abs(t['out'][1]['m_proj']) for t in rows),max(abs(t['out'][1]['c_proj']) for t in rows))
(root/'assessment.json').write_text(json.dumps(dict(groups=tables,grid=grids,extended=extended),indent=2)+'\n')
