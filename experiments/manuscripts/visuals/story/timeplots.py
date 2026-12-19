"""Clock figures 11, 15 and 17 for the science article.

Run /tmp/fieldfilm/.venv/bin/python -B timeplots.py [order-time dilation return]
from this folder. Inputs are the existing numerical archive ../clocks/data.json.
See ../clocks/{extract.py,README.md} for the trajectory provenance.
"""
from kit import *
import kit as g
from math import sin,cos,pi
import json,sys
data=json.loads((Path(__file__).parent/'../clocks/data.json').read_text())

# R535, a clean wide-gap example. Horizontal coordinate follows the periodic
# residue slice from -4 through 10. Crest dots indicate actual discrete maxima.
snaps=data['order']
wave=np.array(snaps['waves'])[:,::5]
assert list(np.argsort(snaps['t'])) == [2,0,1]
assert list(wave.argmax(axis=1))==[3,4,2]

def strip(k,y,answer,focus):
    col=C if k==0 and answer else W if k==focus else M
    active=focus==k or (answer and k==0)
    rect(52,y-76,908,y+76,shade(BG,C,.115 if active else .040),
         C if answer and k==0 else A if active else D,4 if active else 2,15)
    for side in [70,890]:
        for offset in range(-54,55,27):
            rect(side-7,y+offset-5,side+7,y+offset+5,D,r=2)
    txt(130,y-2,'ABC'[k],66,col)
    xs=np.linspace(191,852,15)
    ys=y-221*wave[k,np.arange(-4,11)]
    pts=list(zip(xs,ys))
    poly([(xs[0],y),*pts,(xs[-1],y)],shade(BG,C,.22 if active else .14))
    line(xs[0],y,xs[-1],y,shade(D,C,.22),2)
    path(pts,shade(BG,C,.40),10)
    path(pts,C,5)
    for x,z in pts:circle(x,z,5,W)
    j=np.argmin(ys)
    glow(xs[j],ys[j],45,A,.48)
    circle(xs[j],ys[j],13,A,W,3)
    return xs[j],ys[j]

def order(t):
    start('Which snapshot came in the middle?')
    sorted_=t>=.78
    txt(480,183,'Three snapshots with the times hidden' if t<.18 else
        'Test each choice against the forces' if t<.56 else
        'Only A fits the local forces' if not sorted_ else
        'One possible order',38,C if t>=.56 else M)
    # Advance the film strip by one frame. Only the photographic order changes.
    shift=ease((t-.56)/.22)
    ts=1 if t<.31 else 2 if t<.44 else 0
    tst=.18<=t<.56
    preserve=g.im.copy()
    for k in [-1,0,1,2]:
        y=306+(k+shift)*180
        if y<141 or y>817:continue
        strip(k%3,y,t>=.56,ts if tst else -1)
    for y1,y2 in ((0,220),(751,960)):
        b=(0,g.S*y1,960*g.S,g.S*y2)
        g.im.paste(preserve.crop(b),b[:2])
    if t<.18:
        end('The gold dots mark the wave crests.\nPick a snapshot to put in the middle.')
    elif t<.56:
        end(('B fails the force test.' if ts==1 else 'C fails the force test.'
             if ts==2 else 'A passes the force test.')+'\nThe test also uses nearby field values.',C if ts==0 else W)
    elif not sorted_:
        end('Move C to the top.\nThe crest now shifts right at each step.')
    else:
        end('A is in the middle either way.\nThe sequence also works in reverse.')

# R740 independently evolved rest and tilted initial data. Freeze at the
# interpolated third full turn of the resting oscillator, no constant rates.
moving=data['boost']
cycles=np.maximum(0,np.array(moving['cycles']))
time=np.array(moving['time'])
stop=np.interp(3,cycles[0],time)
assert abs(np.interp(stop,time,cycles[1])-2.0170086)<1.e-6
assert round(100*moving['v']/moving['c'])==75

def dial(x,y,r,col,n):
    glow(x,y,1.43*r,col,.24)
    circle(x,y,r,shade(BG,col,.065),col,5)
    circle(x,y,r-12,None,shade(BG,col,.36),2)
    def tip(p,R):
        return x+R*sin(2*pi*p),y-R*cos(2*pi*p)
    for j in range(36):
        major=j%3==0
        line(*tip(j/36,r-19),*tip(j/36,r-(37 if major else 28)),col if major else M,6 if major else 3)
    # One turn per measured phase cycle. The trailing arc decays behind the hand.
    for i in range(45):
        a=n-.58*(45-i)/45
        if a>=0:
            line(*tip(a,r*.64),*tip(a+.58/45,r*.64),shade(BG,col,.16+.70*i/45),12)
    line(*tip(n,-r*.12),*tip(n,r*.64),W,9)
    circle(x,y,14,W)
    circle(x,y,7,col)
    u,v=tip(n,r*.64)
    glow(u,v,48,col,.72)
    circle(u,v,14,col,W,4)
    pulse=clamp(1-(n%1)*8) if n>=1 else 0
    if pulse:circle(x,y,r+6+14*(1-pulse),None,shade(BG,col,pulse),4)

def dilation(t):
    start('Which clock ticks more slowly?')
    txt(480,175,'Simulated motion at 75% of wave speed',37,M,maxw=875)
    t=clamp((t-.055)/.92)
    for k,(x,col,label) in enumerate([(216,C,'At rest'),(575+t*170,A,'Moving')]):
        n=np.interp(stop*t,time,cycles[k])
        if k:
            for j in [-1,0,1]:
                y=454+42*j
                path([(383+t*14+j*j*19,y),(x-121,y)],shade(BG,A,.47),5)
        txt(x,258,label,44,col)
        dial(x,453,151,col,n)
        txt(x,681,('%0.2f'%n),77,col)
        txt(x,746,'turns',38,M)
    if t<.5:end('We gave one wave a relativistic boost.\nOne turn is one wave cycle.')
    elif t<.895:end('Watch both hands for the same time.\nEach wave sets its own rhythm.')
    else:end('About two turns for every three.\nWe built the boost into the starting wave.')

# R1073 mixed profile, direct sampling on the past-only trend. The badge
# marks location, not oscillator phase. R1081 gives one upper gain per leg.
trip=data['return']
xpos=np.array(trip['x'])
z=np.array(trip['gain'])
limit=5473.272976
gap1=z[450]-limit
gap2=np.mean(z[880:])-z[450]-limit
assert xpos.argmax()==450 and abs(gap2-trip['excess'])<1e-5 and round(gap1+gap2)==-70

def return_trip(t):
    start('Can the total hide a clock error?')
    txt(480,174,'A simulated clock in a prescribed wave',38,M,maxw=860)
    # Linear screen mapping of the tracked position. The two halves have
    # a short pause between them for reading the first result.
    n=round(np.interp(t,[0,.36,.51,.86,1],[0,450,450,960,960]))
    a,b=154,806
    x=a+(b-a)*xpos[n]/xpos.max()
    col=C if t<=.45 else A
    for p in [a,b]:
        circle(p,336,72,None,D,3)
        circle(p,336,61,None,D,2)
    for j in range(1,23):circle(a+(b-a)*j/23,336,4,shade(D,M,.44))
    if x>a+70:line(a,336,x-68,336,C,7)
    if t>.45 and x<b-70:line(x+68,336,b,336,A,7)
    if t>.45:arrow(579,237,381,237,A,6,18)
    elif t<.36:arrow(381,237,579,237,C,6,18)
    glow(x,336,137,col,.50)
    circle(x,336,71,shade(BG,col,.12),col,5)
    for j in range(12):
        q=2*pi*j/12
        line(x+51*cos(q),336+51*sin(q),x+62*cos(q),336+62*sin(q),col,5)
    txt(x,336,'M',58,W)
    txt(a,445,'Start',37,W)
    txt(b,445,'Turn',37,W)
    txt(480,525,'Time gain vs. each half’s limit',39,W)
    for i,(name,value,color,reveal) in enumerate([('Outward',gap1,C,.36),('Return average',gap2,A,.86)]):
        p=260+440*i
        txt(p,592,name,39,color)
        if t>=reveal:
            txt(p,676,('−' if value<0 else '+')+str(abs(round(value))),82,color)
        else:
            for j in range(3):circle(p+33*(j-1),676,8,shade(D,color,.3+.26*cos(27*t-j)))
    txt(480,753,'Millionths of a time unit',35,M,False)
    if t<.36:end('The incoming wave sets a limit\non how much time the clock can gain.')
    elif t<.86:end('The outward reading is below its limit.\nWhat happens on the way back?')
    else:end('The return averages 66 over the limit.\nThe whole trip stays 70 below.')

if __name__=='__main__':
    for stem,fn in [('order-time',order),('dilation',dilation),('return',return_trip)]:
        if len(sys.argv)==1 or stem in sys.argv[1:]:animate(stem,fn,n=84,ms=80,hold=2300)
