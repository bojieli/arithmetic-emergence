import math, json, csv, subprocess, pathlib, tempfile, collections
root=pathlib.Path(__file__).resolve().parent
def read(name):
    with (root/'../../pump'/name).open() as f:return list(csv.DictReader(f))
def integrate(rows):
    jobs=[]
    for r in rows:
        for f in [2,4]:
            jobs.append(' '.join([r[k] for k in ('a','b','c','d','offset','warp','T')]+[r['N'],str(int(r['steps'])*f)]))
    with tempfile.TemporaryDirectory() as d:
        exe=pathlib.Path(d)/'independent'
        subprocess.run(['clang++','-std=c++17','-O3',str(root/'verify.cpp'),'-o',str(exe)],check=True)
        results=subprocess.run([str(exe)],input='\n'.join(jobs)+'\n',capture_output=True,text=True,check=True)
        data=iter([list(map(float,x.split())) for x in results.stdout.splitlines()])
        out=[]
        for r in rows:
            (v,e),(w,f)=next(data),next(data)
            out.append(dict(case=r['group'],matrix=[int(r[k]) for k in 'abcd'],offset=float(r['offset']),warp=float(r['warp']),T=float(r['T']),reported=float(r['Q']),rk4_double=v,rk4_quad=w,drift=f,delta=w-float(r['Q']),refine=w-v))
        return out
def swap(n,eps):
    # Infinite line using a sparse real-space lattice, no Fourier transformations.
    state={(0,'A'):1+0j}
    t=math.pi/2*(1+eps)
    for j in range(n):
        for hop in [0,1]:
            new=collections.defaultdict(complex)
            for (x,u),amp in state.items():
                xx,v=(x-hop,'B') if u=='A' else (x+hop,'A')
                new[x,u]+=math.cos(t)*amp
                new[xx,v]+=-1j*math.sin(t)*amp
            state=new
    return sum(abs(state[n,u])**2 for u in 'AB'),sum(x*abs(a)**2 for (x,u),a in state.items())
if __name__=='__main__':
    rows=read('pump.csv')
    worst=max([r for r in rows if r['group']=='mixed'],key=lambda r:abs(float(r['error_lower'])))
    tests=[rows[0],rows[2],rows[3],worst,next(r for r in rows if r['group']=='fast'),next(r for r in rows if r['group']=='gap' and r['offset']=='0.99')]
    result={'rk4':integrate(tests)}
    swaps=[]
    for row in read('memory.csv'):
        if row['mode']=='2' and row['N']=='256':
            e=round(float(row['T'])*2/math.pi-1,5);n=len(row['word']);p,x=swap(n,e)
            swaps.append(dict(n=n,eps=e,prob=p,mean=x,expected=math.cos(math.pi*e/2)**(4*n),archived_mean=float(row['mean'])))
    result['swap']=swaps
    result['max_mean_diff']=max(abs(r['mean']-r['archived_mean']) for r in swaps)
    result['max_prob_diff']=max(abs(r['prob']-r['expected']) for r in swaps)
    (root/'audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['rk4']);print(result['max_mean_diff'],result['max_prob_diff'])
