from analysis import *
from cmath import exp
def spec(name):
    groups={};meta={}
    for line in Path(name+'.spec').read_text().splitlines():
        v=line.split();t,d=map(int,v[1:3])
        if v[0]=='P':
            a=groups.setdefault(t,[[],[],[]])[d]
            assert int(v[3])==len(a)
            a.append(float(v[4]))
        else:
            meta.setdefault(t,[]).append(list(map(float,v[3:])))
    return groups,meta
def from_spec(name):
    groups,meta=spec(name)
    axis=0 if 'X' in name else 2
    d={}
    for t,parts in groups.items():
        row=parts[axis];n=len(row);total=fsum(row)
        z=sum(v*exp(2j*pi*j/n) for j,v in enumerate(row))
        center=n*atan2(z.imag,z.real)/(2*pi)
        axial=fsum(v*(.2*remainder(j-center,n))**2 for j,v in enumerate(row))/total
        radial=fsum(v*(.2*min(j,len(a)-j))**2 for q,a in enumerate(parts) if q!=axis for j,v in enumerate(a))/total
        r=meta[t][0]
        d[t]=dict(power=total,radial2=radial,axial2=axial,
            radial=sqrt(radial/d.get(0,{}).get('radial2',radial)),axial=sqrt(axial/d.get(0,{}).get('axial2',axial)),
            wrapped=.2*center,resultant=abs(z)/total,omitted=r[2],projector_residual=r[3],
            l1_bound=r[2]*(2+r[2]),max_relative_mass_mismatch=max(abs(y[0]/total-1) for y in meta[t]))
    return d
def compare_spec(name,case):
    groups,_=spec(name);d=from_spec(name)
    c,a,_=moments(case)
    _,raw,p,_=read(case)
    q={}
    for t,w in d.items():
        if t not in p:continue
        axial=groups[t][0 if c['axis']=='X' else 2]
        q[t]=dict(relative_l1=fsum(abs(z-h[0]) for z,h in zip(axial,p[t]))/w['power'],
              radial=a[t]['radial']/w['radial']-1,axial=a[t]['axial']/w['axial']-1,
              delta_x=remainder(a[t]['wrapped']-w['wrapped'],.2*c['n']),
              delta_power=raw[t][8]/w['power']-1,source_tail_bound=w['l1_bound'])
    return q
def result():
    out={}
    for k in sorted(Path().glob('p*.spec')):
        name=k.stem
        out[name]=dict(prediction=from_spec(name))
        for key,s in [('free',name[:-1]+'0'),('active',name)]:
            if Path(s+'.txt').exists():out[name][key]=compare_spec(name,s)
    return out
if __name__=='__main__':
    d=result();Path('predictions.json').write_text(json.dumps(d,indent=1,allow_nan=False)+'\n')
    for k,r in d.items():
        z=r['prediction'][7232];print(k,*(round(z[y],6) for y in ['radial','axial','resultant']),r.get('free',{}).get(7232,{}).get('relative_l1'),r.get('active',{}).get(7232,{}).get('relative_l1'))
