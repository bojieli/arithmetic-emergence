import gzip
from pathlib import Path
from functools import lru_cache
import sys,re,math,json
sys.path.insert(0,str(Path('../coast').resolve()))
import score,interpolate
@lru_cache(maxsize=3)
def load(n,d,L):
    lines=Path(n+'.txt').read_text().splitlines()
    if len(lines)!=221 or not lines[-1].startswith('D '):return dict(error=lines[-1][:25])
    rows=[list(map(float,t.split()[2:])) for t in lines]
    assert all(len(z)==50 for z in rows)
    m=d*5*L
    with gzip.open(n+'.gz','rb')as f:
        full=bytearray(221*32*m)
        for i,z in enumerate(rows):
            j=math.floor(z[10]/(.2/d))
            if 150<=i<=185:
                full[i*32*m:(i+1)*32*m]=f.read(32*m)
            else:
                for a in range(2):
                    for k in range(j-5,j+7):
                        start=16*((i*2+a)*m+k%m)
                        full[start:start+16]=f.read(16)
        assert f.read()==b''
    b=bytes(full)
    assert len(b)==221*32*m
    def split(j):return memoryview(b''.join(b[16*m*(2*t+j):16*m*(2*t+j+1)]for t in range(221))).cast('d')
    return rows,(split(0),split(1))
@lru_cache(maxsize=6)
def channel(n,d,L,which,count):
    archive=load(n,d,L)
    if isinstance(archive,dict):return archive
    rows,data=archive;m=5*d*L;b=data[which];h=.2/d
    rows=[z.copy()for z in rows]
    nodes=list(range(1-count//2,1+count//2))
    for t,z in enumerate(rows):
        x=z[10]/h;j=math.floor(x);frac=x-j
        def value(i):
            a=2*(t*m+i%m)
            return complex(b[a],b[a+1])
        if which==0:
            assert abs(value(j)*(1-frac)+frac*value(j+1)-complex(*z[18:20]))<1.e-11
        w=sum(value(k+j)*math.prod((frac-r)/(k-r)for r in nodes if r!=k)for k in nodes)
        z[18:20]=w.real,w.imag
    return rows,b
def measurement(n,d,L,f,which,count):
    score.read=lambda name,d,L:channel(name,d,L,which,count)
    score.track=lambda *args:interpolate.trajectory(*args,count=count)
    z=score.measure(n,d,L,f)
    if 'error'in z:return z
    z['strict']=z['contamination']<.001 and z['isolated']
    z['eligible']=z['strict']and z['steady']and z['prepared']and z['resolved']
    z['success']=z['eligible']and z['passed']
    return z
def run():
    data={};pairs={}
    for p in sorted(Path().glob('d*L*g*a*.txt')):
        n=p.stem
        d,L,g,A,sign=re.fullmatch(r'd(\d+)L(\d+)g(\d+)a(\d+)(p|n)1',n).groups()
        f=f'd{d}L{L}g{g}a0p1'
        if not Path(f+'.txt').exists():continue
        if g=='0':assert Path(n+'.gz').read_bytes()==Path(f+'.gz').read_bytes()
        if A=='0' or g=='0':continue
        u=data[n]={}
        for index,label in enumerate(('tile','point')):
            row=u[label]=measurement(n,int(d),int(L),f,index,10)
            alt=measurement(n,int(d),int(L),f,index,6)
            if 'error'in row:continue
            row['six']={k:alt[k]for k in ('primary','projection','success')}
            assert row['charge']<1.e-11
        z=u['tile']
        if 'error'in z:print(n,z['error']);continue
        print(n,*(f'{z[k]:.4g}'for k in ('mean','drift','contamination','expected')),z['eligible'],
             *(u[label][m]['ratio']for label in ('tile','point')for m in ('primary','projection')))
    for n,a in data.items():
        k=n[:-2]+'n1'
        if n[-2]!='p'or k not in data:continue
        b=data[k];p=pairs[n]={}
        for label in ('tile','point'):
            if 'error'in a[label]or 'error'in b[label]:continue
            z=p[label]=score.combine(a[label],b[label]);z.pop('trace')
            z['eligible']=a[label]['eligible']and b[label]['eligible']
        if 'tile'in p and p['tile']['eligible']:
            print('eligible',n,*(p[label][m]['ratio']for label in ('tile','point')for m in ('primary','projection')))
    for f,q in (('results',data),('pairs',pairs)):
        Path(f+'.json').write_text(json.dumps(q,allow_nan=False,indent=1)+'\n')
if __name__=='__main__':run()
