"""Two phases of a unit cosine with five periods around a five-site ring."""
from math import pi,cos,radians
from pathlib import Path
from PIL import Image
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'overview'))
import draw as g
from draw import text,line,dot,N,T,R,BG,gray,rule,S
g.here=here
g.start(1088,'Five oscillations, five equal readings','Each step to the next site spans one full oscillation.')
def dashed(a,b,y):
    for u in range(a,b,27):line(u,y,min(b,u+17),y,R,6)
line(48,220,119,220,T,7)
text(136,220,'Wave',35,T,'bold','lm')
dashed(290,365,220)
text(383,220,'Constant',35,R,'bold','lm')
dot(644,220,13,N)
text(672,220,'Site reading',35,N,'bold','lm')
def X(u):return 107+174*(u+.5)
def Y(mid,v):return mid-99*v
centers=[]
for mid,angle in [(453,60),(812,120)]:
    phi=radians(angle)
    val=cos(phi)
    f=lambda u:cos(2*pi*u+phi)
    text(48,mid-166,f'Phase  {angle}°',39,N,'bold','lm')
    text(974,mid-166,'All five read '+('0.5' if val>0 else '−0.5'),38,N,'bold','rm')
    for k in range(5):
        line(X(k),mid-109,X(k),mid+109,rule,3)
    for v,tick in [(1,'1'),(0,'0'),(-1,'−1')]:
        line(107,Y(mid,v),977,Y(mid,v),rule,2)
        text(82,Y(mid,v),tick,31,gray,'normal','rm')
    pts=[(S*X(i/256),S*Y(mid,f(i/256))) for i in range(-128,1153)]
    g.d.line(pts,fill=T,width=6*S,joint='curve')
    dashed(107,977,Y(mid,val))
    for k in range(5):
        assert abs(f(k)-val)<1e-14
        x,y=X(k),Y(mid,val)
        dot(x,y,18,BG);dot(x,y,13,N)
        centers.append((round(x),round(y)))
        text(x,mid+142,str(k),32,N)
    print('phase',angle,'samples',*[f(k) for k in range(5)])
line(44,995,980,995)
text(512,1040,'The phase sets the value shared by sites 0 to 4.',35,N,'normal')
g.save('sampling')
with Image.open(here/'sampling.png') as im:
    for pt in centers:assert im.getpixel(pt)==tuple(bytes.fromhex(N[1:]))
print('Verified all ten readings and displayed marker centers.')
