import sys,subprocess,hashlib,itertools
from pathlib import Path
sys.path.insert(0,str(Path('../../..').resolve()))
from design import *
from analysis import read,timing,pathinfo,bisect_left
from tempfile import TemporaryDirectory
from free import bands
from ball import basis,calculate
def configuration(k,params,dt,mesh):
    s,mu,mx=.2,.9,.75
    c=config(8,120,k,0.,24,32,True,dt)
    c.update(width=s,mu=mu,mx=mx,slope=30*(c['nominal']-c2*k/hypot(mu,speed*k)),alpha=.9 if mesh else 0.)
    p=[tau*j/120 for j in range(-24,25)]
    weight=[exp(-.5*((q-k)/s)**2).real for q in p]
    c['origin']=-c['slope']-30*c2*fsum(w*q/hypot(mu,speed*q) for q,w in zip(p,weight))/fsum(weight)
    c["blend"]=params[0]
    return c
def make(path,exe,ball,params,k,dt,mesh=False):
    c=configuration(k,params,dt,mesh)
    f=Path(path+'.spec')
    if not f.exists():
        s=' '.join(map(str,sequence(c)))+'\n'+(B if mesh else '')
        f.write_text(subprocess.check_output([exe],input=s,text=True))
    obs=read(c,path,True)[0];idx=round(30/dt)
    x=obs[idx]['paths']['charge']['x']
    if mesh:
        value=calculate(ball,path,c,G)
        for key,data in value.items():obs[idx]['paths'][key].update(data)
    else:
        s=' '.join(map(str,[k,.2,.9,.75,c2,mass,c['slope'],x,*params]))
        ball.stdin.write(s+'\n');ball.stdin.flush()
        i,q=map(float,ball.stdout.readline().split())
        obs[idx]['paths']['charge'].update(intensity=i,charge=q)
    return c,obs
def evaluate(c,ref,b,key):
    row=timing(c,ref,b,key);dt=c['cadence']
    limit=round(30/dt)
    if not row['invertible'] or not row['moving']['timelike']:return dict(error=None,base=False,stats=row)
    phase,age,stats=pathinfo(c,b,key,limit)
    zero=pathinfo(c,ref,key,round(32/dt))[0]
    ratios=[]
    for i in range(1,limit+1):
        j=bisect_left(zero,phase[i]);x=dt*(j-1+(phase[i]-zero[j-1])/(zero[j]-zero[j-1]))
        ratios.append((dt*i-x)/(dt*i-age[i]))
    error=max(abs(x-1) for x in ratios);where=max(range(len(ratios)),key=lambda i:abs(ratios[i]-1))
    good=row['floor']>.5 and row['moving']['min_phase_step']>0 and row['path']['passes']
    return dict(error=error,base=good,peak=(where+1)*dt,min=min(ratios),max=max(ratios),endpoint=ratios[-1],floor=row['floor'],pass_fraction=row['delay_summary']['ratio_pass'],stats=row)
def checkcase(label,exe,ball,params,dt,hold=False,mesh=False):
    _,ref=make(label+'k0',exe,ball,params,0.,dt,mesh)
    out=[]
    for k in ((.10,.125,.175,.225) if hold else (.10,)):
        c,r=make(label+f'k{round(k*1000)}',exe,ball,params,k,dt,mesh)
        for key in (('charge','projected') if mesh else ('charge',)):
            z=evaluate(c,ref,r,key)
            print(label,k,params,key,z['base'],*[round(z[a],6) if z.get(a)!=None else None for a in ('error','peak','min','max','endpoint','floor','pass_fraction')],flush=True)
            out.append(dict(label=label,k=k,params=params,dt=dt,mesh=mesh,observer=key,**z))
    return out
def rank(row):
    return (not row['base'],1e10 if row['error']==None else row['error'],row['params'])
if __name__=='__main__':
    import design,ball as balls
    sequence=lambda c:design.sequence(c)+[c['blend'],mass]
    balls.sequence=sequence
    with TemporaryDirectory() as td:
        for source,dest in [('integral.cpp','int'),('kg.cpp','kg'),('plus.cpp','plus'),('sphere.cpp','ball')]:
            subprocess.run(['c++','-O3','-std=c++17',source,'-o',td+'/'+dest],check=True)
        with subprocess.Popen([td+'/int'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)as ball:
            if 'verify' not in sys.argv:
                rows=[]
                for j,params in enumerate([(b/8,) for b in range(-8,13)]):
                    rows+=checkcase(f'search{j}',td+'/kg',ball,params,.1)
                Path('grid.json').write_text(json.dumps(sorted(rows,key=rank),indent=1)+'\n')
            else:
                assert hashlib.sha256(Path('grid.json').read_bytes()).hexdigest()==Path('grid.sha256').read_text().split()[0]
                candidate=json.loads(Path('grid.json').read_text())[0]['params']
                test=checkcase('check',td+'/kg',ball,candidate,.025,True)
                c=configuration(0.,candidate,.1,True)
                B=bands(c);G=basis(c)
                test+=checkcase('mesh',td+'/plus',td+'/ball',candidate,.1,True,True)
                Path('holdout.json').write_text(json.dumps(test,indent=1)+'\n')
            ball.stdin.close()
            assert ball.wait()==0
