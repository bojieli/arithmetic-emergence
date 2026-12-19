"""Post-protocol controls using a combined-potential variant of the archived radial solver."""
from run import *
def combined():
    src=(root/'../../round125/dilute/radial.py').read_text()
    s=src.replace('def solve(N,p,h,lo=-10,hi=9):','def solve(N,p,h,q4,cut,lo=-10,hi=9):')
    s=s.replace('p*beta*v*y**(p-1)','(p*beta*y**(p-1)+3*q4*y**2)*v').replace('beta*y**p-x*x','beta*y**p+q4*y**3-x*x')
    s=s.replace('V=beta/(p+1)*dot(b,[y**p for y in b]);','V=beta/(p+1)*dot(b,[y**p for y in b])+q4/4*dot(b,[y**3 for y in b]);')
    s=s.replace(' return dict(radial=', ''' loss4=sum(v*q4*y**3 for v,y,z in zip(w,b,r) if z<=cut)
 loss5=sum(v*beta*y**5 for v,y,z in zip(w,b,r) if z<=cut)
 total=sum(v*(q4*y**3+beta*y**5) for v,y in zip(w,b))
 return dict(loss4=loss4,loss5=loss5,integral=total,radial=''')
    d={};exec(s,d);return d['solve']
def main():
    z=json.loads((root/'results.json').read_text());solve=combined();out=[]
    for m in (1,2):
        a=next(v for v in z['runs'] if v['m']==m and v['eps']==1 and v['N']==1)
        r=next(v for v in z['shapes'] if v['N']==1)
        for delta in (0.,a['quartic_1pct_loss'],3.96334522e-5,a['quartic_equal'],.001):
            v=solve(1,5,.015,delta/a['quartic_unit'],20*r['rms'])
            assert abs(v['integral']+v['flux']-1)<1e-7
            q=dict(m=m,delta=delta,loss4=v['loss4'],loss5=v['loss5'],flux_outer=v['flux'],
                   rms_ratio=v['rms']/r['rms'],phi_ratio=v['phi']/r['phi'],binding_ratio=v['mu']/r['mu'])
            print(q);out.append(q)
    fixed=[]
    for v in z['runs']:
        if v['N']!=1:continue
        anchor=next(u for u in z['runs'] if u['N']==1 and u['m']==v['m'] and u['eps']==1)
        N=anchor['action']/v['action']
        shape=solve(N,5,.015,0.,200.)
        shape.update(cubic20=1.)
        c=next(u for u in z['coeff'] if u['eps']==v['eps'] and u['m']==v['m'])
        raw=scale(c,shape)
        fixed.append({k:raw[k] for k in ('m','eps','action','N','rms','sites','peak','binding_time','ticks','sink5')})
    (root/'sensitivity.json').write_text(json.dumps(dict(perturbed=out,fixed=fixed),indent=2)+'\n')
    print(fixed)
if __name__=='__main__':main()
