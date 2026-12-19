from scorepanel import *
from data import decode_file,selector,isolate,raw_pair,bracket,location,linear,cubic,speed,sqrt,phase,c2,floor,pi,bisect_left
from analyze import reference
def unpack(h,tile,s,stationary=False):
    d=isolate(h,tile,s,stationary)
    if not stationary:
        m=round(4.5/h);n=2*m+1;start=s*n*2
        for i in range(270,421):
            if i not in d:
                row=tile[i][0]
                d[i]=({j-m:complex(row[start+2*j],row[start+2*j+1])for j in range(n)},None,None)
    return d
def temporal(h,d,t,x,k):
    def sample(j):return cubic(d[t+j*k][0],x/h)
    weights=(8/12,-1/12)if k==1 else (672/840,-168/840,32/840,-3/840)
    v=sum(w*(sample(j)-sample(-j))for j,w in enumerate(weights,1))/(k*.1)
    return -(v/sample(0)).imag
def space(h,d,t,x):
    j=floor(x/h);u=d[t][0]
    grad={a:(u[a-2]-8*u[a-1]+8*u[a+1]-u[a+2])/(12*h)for a in range(j-1,j+3)}
    return -(cubic(grad,x/h)/cubic(u,x/h)).imag
def score(h,stationary,d,ref,k):
    e=location(h,d)
    if not e:return dict(error='pilot')
    v=e['v'];x=e['x'];p=raw_pair(d[294],x,h)
    if not p:return dict(error='timelike')
    candidates=bracket(p,ref)
    if not candidates or len(candidates)>1 and candidates[1][0]-candidates[0][0]<=1e-10:return dict(error='branch')
    _,start,ph=candidates[0]
    margin=2 if k==1 else 16
    ft={t-270:temporal(h,stationary,t,0.,k)for t in range(270+margin,421-margin)}
    g=1/sqrt(1-v*v/c2);F=ref['F']
    values=[];ratios=[]
    for i in range(100):
        point=x+v*i*.1
        if abs(point)>4:return dict(error='range')
        y=linear(d[i+294][0],point/h)
        if i:
            inc=phase(prev/y)
            if inc<=0 or inc>=pi:return dict(error='phase')
            ph+=inc
        prev=y
        if ph<0 or ph>F[-1]:return dict(error='library')
        j=max(1,bisect_left(F,ph))
        age=j-1+(ph-F[j-1])/(F[j]-F[j-1])
        if age<margin or age>=150-margin:return dict(error='stencil')
        if i:ratios.append((i-age+start)/(i*(1-1/g)))
        freq=linear(ft,age)
        a=temporal(h,d,294+i,point,k)/freq
        b=space(h,d,294+i,point)/freq
        norm=a*a-c2*b*b
        if a<=0 or norm<=0:return dict(error='derivative')
        values.append(((a-g)/(g-1),(c2*b+g*v)/(g*v),(sqrt(norm)-1)/(g-1)))
    return dict(v=v,ratio=ratios[-1],accepted=sum(.95<=q<=1.05 for q in ratios),
        peak=[max(map(abs,c))for c in zip(*values)],joint=sum(max(map(abs,t))<=.05 for t in values),history=values)
def run(d,L,cases):
    h=.2/d;out={}
    for n,c in cases.items():
        path=base/(n+'.bin')
        if not path.exists():continue
        tile=decode_file(path,h)[0]
        j=selector(h,tile)[0]
        if not c['velocity']:
            rest=unpack(h,tile,j,True);ref,_=reference(rest,h,tile)
        else:
            moving=unpack(h,tile,j)
            z=out[n]={k:score(h,rest,moving,ref,k)for k in (1,4)}
            print(n,[(x.get('accepted'),x.get('joint'),x.get('error'))for x in z.values()])
    return out
if __name__=='__main__':
    for (d,L),cases in groupings().items():
        marker=f'd{d}L{L}'
        if L==50 or len(sys.argv)>1 and marker not in sys.argv:continue
        ans=run(d,L,cases)
        (base/(marker+'-derivatives.json')).write_text(json.dumps(ans,indent=1,allow_nan=False)+'\n')
