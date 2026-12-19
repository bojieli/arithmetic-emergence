from forecast import *
import tempfile, subprocess
def design_grid():
    old=legacy()
    out=[]
    for d in [0,4,8]:
        for mask,pair in [(3,'HH'),(1,'HL'),(2,'LH')]:
            c=dict(old[d],mask=mask,pair=pair,baseline=d)
            for i in [0,1]:
                if not (mask&(1<<i)):continue
                l=C-design(i+1,0)['base']
                c['previous'+('2' if i else '')]=[previous(l).real,-previous(l).imag]
                if i==0:c.update(base=l,frequency=angle(l)/.8,moving=angle(l)/.8)
            out.append(c)
    a=out[0]
    out.extend([dict(a,bx=-a['bx'],group='mirror'),dict(a,strength=a['strength']//2,group='half'),dict(a,group='equal_amplitude')])
    return [dict(c,index=i,i=10*i) for i,c in enumerate(out)]
def energy(grid,tmp):
    def inputs():
        yield [K,*[fp(t) for t in U],*lapse.G]
        for i,c in enumerate(grid):
            for r in [1,2]:
                j='' if r==1 else '2'
                yield [i,int(bool(c.get('mask',0)&(1<<(r-1)))),c['m'],r,c['steps'],c['q'+j],c['width'],c['amp'],c['speed' if r==1 else 'v2'],*c['previous'+j],*c['cell'+j]]
    proc=subprocess.run([tmp+'/spread'],input=''.join(' '.join(map(str,t))+'\n' for t in inputs()),capture_output=True,text=True,check=True)
    out=[[] for c in grid]
    for line in proc.stdout.splitlines():
        i,r,*vals=line.split()
        a=list(map(float,vals))
        t=dict(zip('action energy negative norm density mean initial'.split(),a[:7]))
        t['cut']=max(abs(a[j]/a[7+j]-1) for j in [0,1,3,4])
        out[int(i)].append(t)
    return out
def schedule(tmp):
    subprocess.run(['c++','-std=c++17','-O3','spread.cpp','-o',tmp+'/spread'],check=True)
    grid=design_grid()
    ll=[legacy()[c['baseline']] for c in grid]
    ref=energy(ll,tmp)
    original=energy(grid,tmp)
    for c,old,new in zip(grid,ref,original):
        c['scale_amp']=[]
        for i in range(2):
            f=1. if c['group']=='equal_amplitude' else sqrt(old[i]['energy']/new[i]['energy'])
            c['scale_amp'].append(f)
            j='cell' if i==0 else 'cell2'
            c[j]=[a*f for a in c[j]]
    matched=energy(grid,tmp)
    for c,a,b in zip(grid,ref,matched):
        if c['group']!='equal_amplitude':
            assert all(abs(x['energy']/y['energy']-1)<1e-12 for x,y in zip(a,b))
    return dict(cases=grid,reference=ref,matched=matched,order=[0,1,2,3,4,5,9,10,11,6,7,8])
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:out=schedule(tmp)
    if '--verify' not in __import__('sys').argv:
        Path('schedule.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    else:
        saved=json.loads(Path('schedule.json').read_text())
        def compare(x,y):
            if isinstance(x,dict):assert x.keys()==y.keys(); [compare(x[k],y[k]) for k in x]
            elif isinstance(x,list):assert len(x)==len(y); [compare(a,b) for a,b in zip(x,y)]
            elif isinstance(x,float):assert abs(x-y)<1e-9*(1+abs(x))
            else:assert x==y
        compare(out,saved)
    for c,z in zip(out['cases'],out['matched']):print(c['index'],c['pair'],c['scale_amp'],[x['density']/x['energy'] for x in z])
