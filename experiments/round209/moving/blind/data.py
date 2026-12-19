import sys,struct,math
from pathlib import Path
sys.path.insert(0,str(Path('../local').resolve()))
from register import *
from collections import Counter
offsets=((0,0,0),(1,0,0),(0,1,0),(0,2,0),(-1,-1,0),(0,0,15),(10,0,-15),(7,-6,15),(-16,12,0))
names=('XY','one','two','three','four','raw','YX','site')
poses=('origin','x','y','yy','minus','axial','right','mixed','far')
def cases(smoke=False):
    d,L=(2,40)if smoke else(4,60)
    return {f'd{d}L{L}{mode}{"n"if v<0 else "p"}{round(abs(v)*1000)}g32':setup(d,L,mode,v,.032)
            for v in ((0.,.2)if smoke else (0.,.2,.35,.275,-.2))
            for mode in (('rest',)if not v else ('boost',)if smoke else ('boost','shift'))}
def decode_file(file,h):
    assert sys.byteorder=='little'
    M=round(4.5/h);R=round(4/h)
    size=2*M+1
    raw=memoryview(Path(file).read_bytes())
    k=0;out=[{}for _ in offsets]
    for t in range(270,421):
        tick,count,has=struct.unpack_from('<iii',raw,k);k+=12
        assert tick==t and count in (1,2) and (t!=294 or count==2) and has==(294<=t<=393)
        for target in out:
            block=raw[k:k+128*count*size].cast('d');k+=128*count*size
            balls=raw[k:k+16*(2*R+1)*has].cast('d');k+=16*(2*R+1)*has
            target[t]=(block,balls)
    assert k==len(raw)
    return out
def selector(h,tile):
    m=round(4.5/h);n=2*m+1;radius=round(3/h)
    pilot=tile[294][0]
    power=[sum(b*b for b in pilot[(s*n+m-radius)*2:(s*n+m+radius+1)*2]) for s in range(8)]
    chosen=max(range(5),key=power.__getitem__)
    assert power[chosen]>0
    return chosen,[sqrt(x/power[chosen])for x in power]
def isolate(h,tile,s,static):
    m=round(4.5/h);n=2*m+1
    assert 0<=s<8
    def channel(d,i):
        k=i*n*2
        return {j-m:complex(d[k+2*j],d[k+2*j+1])for j in range(n)}
    a={}
    for t in (range(270,421)if static else range(294,394)):
        block=tile[t][0]
        U=channel(block,s)
        D={k:beta*v for k,v in channel(block,s+8).items()}if static or t==294 else {}
        a[t]=U,D,None
    return a
def fractions(tile,h,t,z):
    q=tile[t][1];R=round(4/h);k=(1 if z>=0 else -1)*floor(abs(z)/h+.5)
    assert -R<=k<=R
    return q[2*(k+R)],q[2*(k+R)+1]
def location(h,data):
    e=estimate('complex',h,*data[294][:2])
    if 'fail'in e or abs(e['v'])<1.e-7:return None
    return e
def library_at(d,h,x):
    samples=[raw_pair(d[t],x,h)for t in range(270,421)]
    if any(z==None for z in samples):return None
    ph=[0.]
    for a,b in zip(samples,samples[1:]):
        step=phase(a[2]/b[2])
        if not 0<step<pi:return None
        ph.append(ph[-1]+step)
    return dict(H=[q[0]for q in samples],W=[q[1]for q in samples],F=ph)
def origin_weights(c,n,tiles):
    a,stop=read(c,n)
    assert stop is None
    h=c['h'];tile=tiles[0];m=round(4.5/h);coef=0
    check=dict(drift=max(abs(t['Q']/a[0]['Q']-1)for t in a),peak=max(t['peak']for t in a))
    for k in range(270,421):
        t=round(k*.1/h)
        value=complex(*tile[k][0][2*m:2*m+2])
        coef=max(coef,abs(value-a[k]['paths']['axis']['signal']))
    check['center']=coef/max(abs(t['paths']['axis']['signal'])for t in a)
    check['spheres']=max(abs(z-a[k]['paths']['drift'][label])for k in range(294,394)
            for z,label in zip(fractions(tile,h,k,0.),('intensity','charge')))
    original=Path('../local')/(n+'.txt')
    if original.exists():
        lines=Path(n+'.txt').read_text().splitlines()
        expected=[t for t in original.read_text().splitlines()if t.startswith('D ')]
        assert len(lines)==len(expected)
        check['global']=max(abs(float(z)-float(w))for x,y in zip(lines,expected)for z,w in zip(x.split()[1:],y.split()[1:]))
        raw=row_data(c,'../local/'+n,False)
        block=isolate(h,tile,0,not c['velocity'])
        check['aperture']=max(abs(z-raw[k][i][j])for k,b in block.items()for i in (0,1)for j,z in b[i].items())
    assert max(v for k,v in check.items()if k!='peak')<1e-7 and check['peak']<1
    return check
