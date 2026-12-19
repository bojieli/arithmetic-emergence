from bisect import bisect_left
from score import *
doc=['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="630" viewBox="0 0 1220 630"><rect width="1220" height="630" fill="#f2f6f6"/>']
navy='#18324a';teal='#00756a';rust='#ad4829';blue='#3b64a4'
def text(x,y,s,a='start',z=22,w=400,color=navy):
    doc.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{z}" font-weight="{w}" text-anchor="{a}" fill="{color}">{s}</text>')
def line(x,y,u,v,color,t=1):
    doc.append(f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-width="{t}"/>')
def series(a,b,c):
    h=c['cadence'];p,age,st=pathinfo(c,b,'projected',300);ref=pathinfo(c,a,'projected',320)[0]
    z=[]
    for i in range(1,301):
        j=bisect_left(ref,p[i]);cal=h*(j-1+(p[i]-ref[j-1])/(ref[j]-ref[j-1]))
        z.append((i*h,(i*h-cal)/(i*h-age[i])))
    return z
text(48,52,'One endpoint can hide a large early timing error',z=34,w=700)
text(48,89,'Inferred delay divided by path prediction   ·   k = .125, d = 8   ·   projected charge center',z=22)
data=[]
for key in (False,True):
    c,a=fetch(8,0.,key);_,b=fetch(8,.125,key);data.append(series(a,b,c))
c['mx']=.75
data.append(series(*[read(c,'shape/meshk'+str(i),True)[0] for i in (0,125)],c))
for x,name,color in [(60,'Constant initial ratio',rust),(414,'Positive frequency',blue),(764,'Adjusted transverse phase',teal)]:
    line(x,133,x+32,133,color,5);text(x+44,140,name,z=22,w=700,color=color)
for j,(lo,hi,labels) in enumerate([(.50,2.25,[.5,1.,1.5,2.]),(.875,1.125,[.90,.95,1.,1.05,1.10])]):
    a=111+j*591;b=a+481;top=222;bottom=537
    X=lambda t:a+t/30*(b-a)
    Y=lambda z:bottom-(z-lo)/(hi-lo)*(bottom-top)
    text(a,194,('All preparations','Positive branch in detail')[j],z=24,w=700)
    doc.append(f'<rect x="{a}" y="{Y(1.05)}" width="{b-a}" height="{Y(.95)-Y(1.05)}" fill="#c8e6dd"/>')
    for y in labels:
        line(a,Y(y),b,Y(y),navy if y==1 else '#b1c2ce')
        text(a-13,Y(y)+7,f'{y:.2f}','end',19)
    for x in range(0,31,5):
        line(X(x),bottom,X(x),bottom+5,navy);text(X(x),bottom+29,str(x),'middle',19)
    line(a,top,a,bottom,navy);line(a,bottom,b,bottom,navy)
    for col,q in list(zip((rust,blue,teal),data))[j:]:
        points=' '.join(f'{X(x):.3f},{Y(y):.3f}'for x,y in q)
        assert all(lo<y<hi for x,y in q)
        doc.append(f'<polyline points="{points}" stroke="{col}" stroke-width="3" fill="none"/>')
text(601,608,'Elapsed time     ·     Shaded region marks the ±5% interval','middle',22)
Path('timing.svg').write_text('\n'.join(doc+['</svg>'])+'\n')
