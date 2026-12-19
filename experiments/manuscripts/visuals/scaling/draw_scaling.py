"""Recompute nearest-neighbor halving ratios from R1160 and draw one mobile figure."""
import csv,sys
from pathlib import Path
from math import log2
from hashlib import sha256
from PIL import Image
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'overview'))
import draw as g
from draw import text,line,box,dot,N,T,R,BG,gray,rule,soft
g.here=here
source=here.parents[2]/'round1160'/'cycles'
print('data.log SHA256',sha256((source/'data.log').read_bytes()).hexdigest())
sizes=[5,7,9,11]
P={}
for record in (source/'data.log').read_text().splitlines():
    n,mix,both,d,dt,peak,err=record.split()
    if float(mix)!=0 or int(d) not in (16,32) or float(dt)!=.05:continue
    key=(int(n),int(both),int(d))
    assert key not in P and float(peak)>0
    P[key]=float(peak)
assert len(P)==16
ratios={}
for n in sizes:
    for both in (0,1):
        ratios[n,both]=P[n,both,16]/P[n,both,32]
        assert abs(log2(ratios[n,both])-(1 if both else n-2))<.01
# Verify independently against the archived scorer's rounded values.
ref={}
for row in (source/'score.log').read_text().splitlines()[1:-1]:
    vals=row.split()
    if float(vals[1])==0:
        ref[int(vals[0]),int(vals[2])]=float(vals[7])
assert ref.keys()==ratios.keys()
with (here/'ratios.csv').open('w',newline='') as f:
    writer=csv.writer(f)
    writer.writerow(('N','launch','peak_d16','peak_d32','ratio','log2_ratio'))
    for (n,both),v in ratios.items():
        assert abs(v-ref[n,both])<.5001e-6
        writer.writerow([n,'mixed' if both else 'single',P[n,both,16],P[n,both,32],v,log2(v)])
        print(n,'mixed' if both else 'single',f'{v:.9f}',f'{log2(v):.8f}')

g.start(1080,'Halving the initial amplitude','How much smaller is the peak fractional charge change?')
def mark(x,y,col):
    if col==T:
        dot(x,y,13,T)
    else:
        box(x-12,y-12,x+12,y+12,R,1)
for y,col,label,detail in [(223,T,'Single mode','Lowest positive frequency'),(288,R,'Mixed modes','Add the highest frequency')]:
    mark(62,y,col)
    text(97,y,label,36,col,'bold','lm')
    text(408,y,detail,33,N,'normal','lm')
def x(i):return 253+208*i
def y(v):return 820-47*log2(v)
for tick in (1,4,16,64,256,1024):
    line(141,y(tick),960,y(tick),rule,2)
    text(121,y(tick),str(tick)+'×',30,gray,'normal','rm')
for i,n in enumerate(sizes):
    text(x(i),862,str(n),37)
for b,col in [(0,T),(1,R)]:
    values=[ratios[n,b] for n in sizes]
    for i in range(len(sizes)-1):
        line(x(i),y(values[i]),x(i+1),y(values[i+1]),col,6)
    for i,value in enumerate(values):
        center=y(value)
        mark(x(i),center,col)
        label=(f'{value:.3f}' if b==0 else f'{value:.5f}')+'×'
        lx=x(i)-(48 if b==0 else 0)
        box(max(139,lx-91),center-78,lx+91,center-35,BG,0)
        text(max(lx,205),center-56,label,36,col)
text(545,921,'States in the internal cycle',36)
line(44,963,980,963)
text(512,1000,'An 8× reduction leaves one eighth of the change.',33,N,'normal')
text(512,1045,'Each step up the scale multiplies the ratio by four.',31,gray,'normal')
g.save('scaling')
with Image.open(here/'scaling.png') as im:
    for i,n in enumerate(sizes):
        for b,col in enumerate([T,R]):
            rgb=bytes.fromhex(col[1:])
            assert im.getpixel((x(i),round(y(ratios[n,b]))))==tuple(rgb)
    print('Eight marker positions and colors verified.')
