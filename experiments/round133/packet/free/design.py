from pathlib import Path
s=Path('../calibrate.cpp').read_text()
s=s.replace('int n,r,N,W,T,R; double s','int n,r,N,W,T,R; double sx,s').replace('>>R>>s>>q','>>R>>sx>>s>>q')
s=s.replace('int b=(N+i)%5;y[b]+=cell[b]*polar(exp(-.5*pow(dx*i/s,2)),-x*i)/sqrt(N/5.);','''int b=(N+i)%5;
      double g=abs(dx*i)/sx;
      double cut=g>=3?0.:g<=2?1.:pow(cos(pi*.5*(g-2)),2);
      y[b]+=cell[b]*polar(cut*exp(-.5*g*g),-x*i)/sqrt(N/5.);''')
s=s.replace('for(int j=-R;j<=R;j++){','for(int j=-R;j<=R;j++){')
Path('calibrate.cpp').write_text(s)
t=Path('../prepare.py').read_text()
t=t[:t.index('def setup')]+'''def setup(n,beta,group='primary',source=.03,probe=.01,reverse=False,swapped=False,comove=False,span=160,offset=36):
    return dict(n=n,beta=beta,v=beta*speed(n),M=span*n*5,W=span*n*5,T=64,amp=probe,source=source,width=10.,sx=5.5,bx=-offset if reverse else offset,group=group,swapped=swapped,comove=comove)
def designs():
    a=[setup(n,b) for n in [2,4,8] for b in [0,.5,.68,.8]]
    a+=[setup(4,.68,group='mirror',reverse=True),setup(4,.68,group='half_source',source=.015),setup(4,.68,group='half_probe',probe=.005),setup(4,.68,group='swapped',swapped=True),setup(4,.68,group='comoving',comove=True),setup(4,-.68,group='reverse'),setup(4,.68,group='larger',span=200),setup(4,.68,group='blank',source=0.)]
    a+=[setup(16,b,group="fine") for b in (0,.68,.8)]
    return a
'''+t[t.index('class calibrator:'):]
t=t.replace("key=n,v,c['width'],r","key=n,v,c['M'],c['width'],r").replace("R,c['width']","R,c['sx'],c['width']").replace('R=18','R=32').replace('speed18','speed32').replace('speed22','speed44').replace('get(p,22)','get(p,44)')
t=t.replace("a=[C.calibrate(c,r) for r in [1,2]]","""j=1 if c['swapped'] else 0
        a=[C.calibrate(c if l==j or c['comove'] else dict(c,v=0.),l+1) for l in [0,1]]
        c.update(probe=j,bw=0 if c['comove'] else c['v']*.4*c['T'])
        assert abs(c['bx'])>6*c['sx']""")
t=t.replace("z['speed44']-c['v']","z['speed44']-z['speed32']")
Path('prepare.py').write_text(t)
