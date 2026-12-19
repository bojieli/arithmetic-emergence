from predictor import *
def load(path):
    out={}
    for z in Path(path).read_text().splitlines():
        v=z.split();j,l=map(int,v[1:3])
        assert int(v[0])==0 and (j,l) not in out and len(v)==(21 if l==0 else 19)
        out[j,l]=list(map(float,v[3:]))
    return out
if __name__=='__main__':
    obs=load('raw.txt');base=load('reference.txt')
    r,t,p,*_=get(32);P=r['horizon'];plan=json.loads(Path('schedule32.json').read_text())
    forecast=json.loads(Path('forecast.json').read_text());T=forecast['T']
    assert len(obs)==12*len(T) and set(base)<=set(obs) and len(base)==648
    print('max overlap',max(abs(a-b) for key in base for a,b in zip(base[key],obs[key])))
    out=[]
    for j,d in enumerate(plan):
        pre=[complex(*u) for u in forecast['F'][j]]
        z=[]
        for u in T:
            x,y,h,k=obs[j,u][12:16]
            z.append((complex(h,k)-p.conjugate()*complex(x,y))/(p-p.conjugate())*cmath.exp(1j*t*u)/complex(*d['ref']))
        err=[abs(a-b) for a,b in zip(z,pre)]
        q=dict(j=j,name=d['name'],D=d['D'],obs=[[v.real,v.imag] for v in z],pred=forecast['F'][j][-1],
              peak_error=max(err),late_error=max(v for v,t0 in zip(err,T) if t0>P),end_error=err[-1],end_abs=abs(z[-1]))
        if j%4==0:
            a=width(T,z,P);b=width(T,pre,P)
            q.update(obswidth=a,predwidth=b,relative=a[2]/b[2]-1 if a else None)
            print(j,a,b,q['relative'],z[-1],err[-1])
        out.append(q)
    print('worst discrepancy',max(x['peak_error'] for x in out))
    Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
