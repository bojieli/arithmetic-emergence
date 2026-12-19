"""Independent ray-crossing decoder, unit-cell shift and rectangular variance."""
import csv,math,random,statistics,json,pathlib
from dual import area,path,wind
root=pathlib.Path(__file__).resolve().parent
def crossings(loop,p):
    ans=0
    for a,b in zip(loop,loop[1:]+loop[:1]):
        # half-open horizontal ray convention; clockwise positive
        if (a.imag>p.imag)==(b.imag>p.imag):continue
        x=a.real+(b.real-a.real)*(p.imag-a.imag)/(b.imag-a.imag)
        if x>p.real:ans+=1 if b.imag<a.imag else -1
    return ans
def sites(x,y,loop):
    xs=[z.real for z in loop];ys=[z.imag for z in loop]
    return [complex(i+x,j+y) for i in range(math.floor(min(xs)),math.ceil(max(xs))) for j in range(math.floor(min(ys)),math.ceil(max(ys)))]
def sample(loop,x,y):
    return sum(crossings(loop,p) for p in sites(x,y,loop))
def main():
    out=[];rng=random.Random(301)
    for name,loop in [('aligned',path(3,4)),('quarter',path(3.25,4)),('two_axes',path(3.25,3.625)),
                     ('distorted',[.12+.08j,-.11+3.78j,3.02+4.23j,2.8-.23j]),
                     ('bow',[0j,2+3j,3+0j,2j]),('twice',path(3,4)*2)]:
        exact=area(loop)
        values=[sample(loop,(i+.5)/64,(j+.5)/64) for i in range(64) for j in range(64)]
        mean=statistics.mean(values);variance=statistics.pvariance(values)
        if name in ('aligned','quarter','two_axes'):
            a=loop[2].real;b=loop[1].imag
            f=a%1;g=b%1
            assert mean==exact and variance==a*a*g*(1-g)+b*b*f*(1-f)+f*(1-f)*g*(1-g)
        checks=0
        for _ in range(20):
            x,y=rng.random(),rng.random()
            pts=sites(x,y,loop);expected=sample(loop,x,y)
            for n in (128,512,2048,8192):
                measured,ok=wind(loop,pts,n)
                if ok:break
            if ok:
                assert measured==expected
                checks+=1
        out.append(dict(path=name,area=exact,mean=mean,variance=variance,low=min(values),high=max(values),certified=checks))
    (root/'offsets.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
if __name__=='__main__':main()
