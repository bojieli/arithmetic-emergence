"""Reproduce graph gravity diagnostics. Python 3.10+ and C++17."""
from pathlib import Path
import math, os,subprocess,csv,io,tempfile,collections,json
D=Path(__file__).resolve().parent
def nbr(v,g):
    # These are normal-form exponents, not assigned spatial coordinates.
    x,y,z=v
    yield x-1,y,z
    yield x+1,y,z
    if g=='H':
        yield x,y+1,z+x
        yield x,y-1,z-x
    else:
        yield x,y+1,z
        yield x,y-1,z
        yield x,y,z-1
        yield x,y,z+1
def graph(g):
    zero=(0,0,0)
    seen={zero};layer=seen.copy();counts=[1]
    for i in range(32):
        layer={u for v in layer for u in nbr(v,g)}-seen
        seen.update(layer);counts.append(len(seen))
    paths={zero:1};returns=[]
    for t in range(13):
        total=(4 if g=='H' else 6)**t
        assert sum(paths.values())==total
        returns.append(paths.get(zero,0)/total)
        new=collections.Counter()
        for v,c in paths.items():
            for u in nbr(v,g):new[u]+=c
        paths=new
    return counts,returns
def slope(y,lo,hi,step=1,offset=0):
    points=[(math.log(i+offset),math.log(y[i])) for i in range(lo,hi+1,step)]
    mx,my=(sum(p[k] for p in points)/len(points) for k in (0,1))
    return sum((x-mx)*(v-my) for x,v in points)/sum((x-mx)**2 for x,v in points)
def run(exe,g,L,Y,Z,T):
    r=subprocess.run([exe,str(L),str(Y),str(Z),str(T),g],check=True,capture_output=True,text=True)
    data=list(csv.reader(io.StringIO(r.stdout)))
    return ([float(row[2]) for row in data if row[0]=='G'],[float(row[2]) for row in data if row[0]=='P'])
def exps(G):
    force=[x-y for x,y in zip(G,G[1:])]
    return dict(potential=-slope(G,8,24),force=-slope(force,8,24,offset=.5),
                two_point=math.log2(G[8]/G[16]),G8=G[8],G16=G[16])
def main():
    out={}
    with tempfile.TemporaryDirectory() as tmp:
        exe=Path(tmp)/'green'
        subprocess.run([os.environ.get('CXX','clang++'),'-std=c++17','-O3',D/'green.cpp','-o',exe],check=True)
        for g in ['H','E']:
            V,p=graph(g)
            _,h0=run(exe,g,64,64,512 if g=='H' else 64,256)
            _,h1=run(exe,g,80,128,1024 if g=='H' else 128,256)
            assert max(abs(x-y) for x,y in zip(p,h1))<1e-11
            assert max(abs(x) for x in h1[1::2])<1e-12
            assert abs(sum(h1)-run(exe,g,80,128,1024 if g=='H' else 128,0)[0][0])<.1
            c,_=run(exe,g,96,256,4096 if g=='H' else 256,0)
            f,_=run(exe,g,192,512,16384 if g=='H' else 512,0)
            assert 0<sum(h1)<f[0]
            assert abs(f[0]-f[1]-1)<1e-6
            ds=-2*slope(h1,64,256,step=2)
            dv=slope(V,12,32)
            theory=4 if g=='H' else 3
            assert abs(ds-theory)<.1 and abs(dv-theory)<.2
            assert abs(exps(f)['force']-(theory-1))<.2
            out[g]=dict(dV=dv,dS=ds,dS_coarse=-2*slope(h0,64,256,step=2),
                       return256=h1[-1],fine=exps(f),coarse=exps(c),volume=V,heat=h1,green=f)
    # Dynamics ablation. An ideal ray follows forced successive X moves.
    # A source-dependent wait per vertex changes weighted travel times only when supplied.
    delay=out['H']['green']
    records=[]
    for strength in [0,1,2,4]:
        for coupling in [0,.5]:
            path=[(i,0,0) for i in range(-12,13)]
            assert all(v in list(nbr(u,'H')) for u,v in zip(path,path[1:]))
            waits=[1+coupling*strength*delay[abs(x)] for x,_,_ in path[:-1]]
            clock=math.fsum(waits)
            assert (clock==24)==(strength*coupling==0)
            records.append(dict(amplitude=strength,coupling=coupling,travel_time=clock,origin_wait=waits[12]))
    out['clock_control']=records
    (D/'gravity.json').write_text(json.dumps(out,indent=2)+'\n')
    for g in ['H','E']:print(g,{k:v for k,v in out[g].items() if k not in ['volume','heat','green']})
    print(records)
if __name__=='__main__':main()
