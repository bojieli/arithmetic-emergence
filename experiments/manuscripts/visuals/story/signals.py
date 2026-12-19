"""Article figures 4–7. Use kit.py and archived detector and torque data.
Run /tmp/fieldfilm/.venv/bin/python signals.py from this directory.
"""
import csv
from collections import Counter
from math import cos, sin, pi, isqrt
from pathlib import Path
from scaling_curve import scaling
import kit as g
from kit import *

BASE=Path(__file__).resolve().parent.parent
def point(x,y,r,j,n):
    a=2*pi*j/n-pi/2
    return (x+r*cos(a),y+r*sin(a))
def arc(x,y,r,i,j,n,c,w=4):
    count=max(3,int(abs(i-j)*r*2*pi/n/4))
    path([point(x,y,r,i+(j-i)*q/count,n) for q in range(count+1)],c,w)
def read(fn):
    with (BASE/fn).open()as f:return list(csv.DictReader(f))
def detectors():
    rows=read('algebra/detectors.csv')
    assert len(rows)==125
    for key,count in [('heisenberg',18),('carry',39)]:
        values=[round(float(row[key]),9)for row in rows]
        unique=sorted(set(values))
        assert len(unique)==count
        stacks=Counter()
        objects=[]
        for j,val in enumerate(values):
            objects.append((j,unique.index(val),stacks[val]))
            stacks[val]+=1
        yield count,objects
DETECTORS=list(detectors())
def inference(t):
    start('Same frequencies. Different readings.')
    txt(480,194,'125 readings from each system',43,W)
    sort=ease((t-.25)/.59)
    for index,(cx,color,name) in enumerate([(251,C,'Heisenberg'),(709,A,'Carry')]):
        cy=489
        n,objs=DETECTORS[index]
        glow(cx,cy,218,color,.10)
        if t<.31:
            wave=ease(t/.31)
            circle(cx,cy,14+wave*150,None,shade(color,BG,wave*.75),6)
            orb(cx,cy,18*(1.-wave)+6,color)
        if sort<1: circle(cx,cy,164,None,shade(D,BG,sort),2)
        for j,col,level in objs:
            x0,y0=point(cx,cy,164,j,125)
            x1,y1=point(cx,cy,116+6.2*level,col,n)
            f=ease((t-.25-.065*(j%5)/4)/.53)
            x=x0+(x1-x0)*f;y=y0+(y1-y0)*f
            intensity=.42+.58*ease((t-.14)/.15)
            cc=shade(BG,color,intensity)
            if f>.99:
                # Each group occupies one angle. Each reading adds one radial segment.
                arc(cx,cy,116+6.2*level,col-.34*ease((f-.99)*100),col+.34*ease((f-.99)*100),n,cc,4.8)
            else:
                circle(x,y,3.3,cc)
        if t>=.84:
            txt(cx,cy-20,n,108,color)
            txt(cx,cy+51,'values',37,W)
        txt(cx,735,name,48,color)
    if t<.25:end('A single tap sets both\nsystems vibrating.')
    elif t<.84:end('Group the readings that match\nat the lowest positive frequency.')
    else:end('At the lowest positive frequency,\nequal readings form a stack.')
def number(x,y,v,col,ring=False):
    if ring:
        circle(x,y,45,shade(BG,col,.18),col,4)
    else:
        circle(x,y,45,shade(BG,col,.12),D,3)
    txt(x,y,str(v).replace('-','−'),44,col)
def loss():
    # K of the source in the 15-state projector of ../algebra/loss.py.
    K={(a,b):3*(a==0)+5*(b==0)-2 for a in range(3)for b in range(5)}
    absent={(1,0),(0,1),(0,4),(1,1),(2,4)}
    seen=Counter(v for k,v in K.items()if k not in absent and k!=(0,0))
    odd=[v for v,n in seen.items()if n%2]
    assert odd==[3]
    seen.update(odd+[6])
    s=-sum(seen.elements())//2
    q=(90-sum(v*v for v in seen.elements()))//2
    gap=isqrt(2*q-s*s)
    a,b=(s-gap)//2,(s+gap)//2
    seen.update([a,a,b,b])
    assert seen==Counter(K.values()) and (a,b)==(-2,1)
    start('Can we recover five lost readings?')
    txt(292,181,'10 known',44,C)
    txt(651,181,'5 recovered',44,A)
    txt(433,273,'All but the source come in pairs',36,W)
    number(798,271,6,C)
    labels=[-2,-2,-2,1,3,a,b]
    for i,value in enumerate(labels):
        x=114+i*122
        c=A if i>=4 else D
        line(x,430,x,499,c,6)
        for j in range(2):
            missing=i>=5 or (i==4 and j==1)
            if missing:glow(x,398+134*j,92,A,.19)
            number(x,398+134*j,value,A if missing else C,missing)
    txt(480,647,'The lone 3 needs another 3.',43,W)
    txt(480,726,'The last two pairs add to −2.',40,A)
    end('Their squares add to 10.\nOnly (−2, −2) and (1, 1) fit.')
    save('loss')
def sampling():
    start('How can a wave look constant?')
    txt(480,170,'One full wave between neighboring sites',38,C)
    cx,cy,r,amp=480,511,178,71
    phi=pi/3
    def sample(u):
        return point(cx,cy,r+amp*cos(2*pi*u+phi),u,5)
    observed=r+amp*.5
    glow(cx,cy,281,C,.15)
    for k in range(65):
        arc(cx,cy,observed,k,k+.54,65,A,5)
    path([sample(j/250)for j in range(1251)],C,9)
    for j in range(5):
        x,y=sample(j)
        assert abs(cos(2*pi*j+phi)-.5)<1e-13
        orb(x,y,21,A)
        dx,dy=point(cx,cy,273,j,5)
        txt(dx,dy,'0.5',45,A)
    txt(cx,cy-22,'All five',36,W)
    txt(cx,cy+25,'match',36,W)
    end('Each site catches the wave\nat exactly the same point in its cycle.')
    save('sampling')
if __name__=='__main__':
    loss();scaling();sampling()
    animate('inference',inference,n=74,ms=90,hold=2450)
