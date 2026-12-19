from score import *
from tempfile import TemporaryDirectory
from pathlib import Path
def build_continuum(exe):
    t=Path('plus.cpp').read_text()
    t=t.replace('    for(int b=0;b<5;b++){','    for(int b=0;b<1;b++){')
    i=t.index('    double root,re,im,weight;');j=t.index('    Z coef=',i)
    t=t[:i]+'''    double beta=pow(.5*(1+1/r),2),mass2=beta*(1+r*r)/2*K0*(5-sqrt(5.))/2;
    double re=1.,im=0.,weight=1.;
    double lambda=mass2+c2*(q[i]*q[i]+q[j]*q[j]);
'''+t[j:]
    i=t.index('      double l=lambda+disp[a]');j=t.index('          line[idx',i)
    t=t[:i]+'''      double omega=sqrt(lambda+c2*q[a]*q[a]);
      double freq=omega/beta;
      Z strobe=polar(1.,omega*h*space);
      Z e0=1.;
      for(int idx=0;idx<T;idx++){
          Z f=Z(e0.real(),-e0.imag()*(alpha?alpha/freq:1.))*A[a];
          Z p=Z(-freq*e0.imag(),-e0.real()*(alpha?alpha:freq))*A[a];
'''+t[j:]
    t=t.replace('          f*=s;', '          e0*=strobe;')
    t=t.replace('polar(1.,q[i]*h*a)*((1-b)+polar(b,q[i]*h))','polar(1.,q[i]*x)')
    Path('kg.cpp').write_text(t)
    subprocess.run(['c++','-O3','-std=c++17','kg.cpp','-o',exe],check=True)
def cases():
    for d in (16,32,64,128):
        yield d,120,.1,True
    for L in (120,240):
        for dt in ((.1,.025) if L==120 else (.1,)):
            for pos in (True,False):
                yield None,L,dt,pos
if __name__=='__main__':
    import time
    out=[]
    with TemporaryDirectory() as td:
        kg=td+'/kg';build_continuum(kg)
        exe=td+'/plus'
        subprocess.run(['c++','-O3','-std=c++17','plus.cpp','-o',exe],check=True)
        for d,L,dt,pos in cases():
            B=None;start=time.monotonic()
            for k in (0.,.1,.125,.15,.2):
                item=f'grid{d}L{L}n{round(1000*dt)}p{int(pos)}k{round(1000*k)}'
                f=Path(item+'.spec')
                c=config(d or 8,L,k,0.,L//5,32,True,dt)
                if not d and pos:c['alpha']=0.
                if not f.exists():
                    if B==None:B=bands(c) if d else ''
                    text=' '.join(map(str,sequence(c)))+'\n'+B
                    f.write_text(subprocess.check_output([exe if d else kg],input=text,text=True))
                x=read(c,item,True)[0]
                if k==0:
                    rest=x
                    continue
                z={key:timing(c,rest,x,key)for key in ('charge','projected','drift')}
                out.append(dict(d=d,L=L,k=k,dt=dt,pos=pos,records=z))
                print(d,L,dt,pos,k,*(round(z[key]['samples'][-1]['ratio'],7)for key in z),round(z['charge']['delay_summary']['ratio_pass'],4),round(time.monotonic()-start,2),flush=True)
        Path('refinement.json').write_text(json.dumps(out,indent=1)+'\n')
