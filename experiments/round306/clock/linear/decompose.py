from pathlib import Path
from statistics import mean
import json
def read(p):return json.loads(p.read_text())
def bounds(v):return [min(v),max(v)]
def summarize(rows):
    x=list(rows)
    values={k:[r[k]['ratio']for r in x]for k in 'ABCDEF'}
    a,b,c,d,e,f=[values[k]for k in 'ABCDEF']
    diff=lambda x,y:[abs(a-b)for a,b in zip(x,y)]
    ab,bc=diff(a,b),diff(b,c)
    m=len(x)
    return dict(n=m,AminusB=bounds([u-v for u,v in zip(a,b)]),
       BminusC=bounds([u-v for u,v in zip(b,c)]),dominates=sum(t>r for t,r in zip(ab,bc)),
       share=bounds([(u-v)/(u-w)for u,v,w in zip(a,b,c)if u!=w]),
       larger_than_box=sum(t>abs(r-1)for t,r in zip(ab,c)),
       larger_than_total=sum(t>abs(r-1)for t,r in zip(ab,a)),
       surrogate_disagreement=max(abs((u-v)-(y-w))for u,v,y,w in zip(a,b,d,c)),
       R340max=max(diff(b,f)),R340checks=sum(r['B']['accepted']!=r['F']['accepted']for r in x),
       R340verdict=sum(r['B']['timing']!=r['F']['timing']for r in x),
       stats={k:dict(bounds=bounds(v),mae=mean(abs(t-1)for t in v),passes=sum(z[k]['timing']for z in x),
                  relative=sum(z[k]['accepted']for z in x))for k,v in values.items()})
def main():
    full={};out={}
    for p in sorted(Path().glob('speedd*.json')):
        obj=read(p);key=p.stem[5:]
        extra=read(Path('tapered'+key+'.json'))
        for n,z in obj['records'].items():
            if 'rest'in n:continue
            z['F']=extra[n]['clock']
            assert all('ratio'in r for r in z.values())
            full[n]=z
        out[key]={k:summarize(z for n,z in full.items()if k in n and key in n)for k in ('boost','shift')}
    out['total']={k:summarize(z for n,z in full.items()if k in n)for k in ('boost','shift')}
    assert len(full)==48
    Path('decomposition.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
    for key,v in out.items():
        z=v['boost'];print(key,z['dominates'],z['share'],z['R340max'],[(k,round(r['mae'],6),r['relative'])for k,r in z['stats'].items()])
if __name__=='__main__':main()
