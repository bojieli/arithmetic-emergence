"""X article, figures 23–25. Run /tmp/fieldfilm/.venv/bin/python gravity.py.

23 uses the R769 centroid archive and acceleration estimates from ../gravity.
The marker centers move by 30 times the measured displacement. The sphere
radii, contours and arrows are symbols. Every eighth recorded time is shown.
24 uses both 1D records in ../overview/illustration.csv. The animated wave is
the quintic incident profile evaluated at lab time, on a common scale. The
bright dot marks the predicted receiver position at incident field height.
Each minute-style hand shows clock minus lab time on a 60-unit dial. Both
measured clock offsets appear numerically. There is no electromagnetic model.
25 compares analytic neutral propagation to first-order weak point lensing.
The rays share horizontal position, which does not encode a time-delay test.
The weak-field expression uses a deliberately exaggerated coefficient .14.
"""
from kit import *
from PIL import ImageSequence, ImageChops
from math import sin, cos, pi, sqrt, hypot
from pathlib import Path
import numpy as np

BASE=Path(__file__).resolve().parent.parent
def data(folder,name):
    return np.loadtxt(BASE/folder/(name+'.csv'),delimiter=',',skiprows=1).T

times,left,right,dist=data('gravity','centers')
seps,acc=data('gravity','acceleration')
exponent=-np.polyfit(np.log(seps),np.log(acc),1)[0]
assert abs(exponent-2.01582613)<1e-7 and len(seps)==7
np.testing.assert_allclose(dist,200+right-left,atol=2e-9,rtol=0)
np.testing.assert_array_equal(times,np.arange(761))
r,t,x,field,first,second,_=data('overview','illustration')
def wave(z,t,ratio):
    f=np.clip(1-np.abs((np.sqrt(.95)*t-z-96)/32-1),0,1)
    return 1+(ratio-1)*f**3*(10-15*f+6*f*f)
np.testing.assert_allclose(wave(x,t,r),field,atol=1e-11,rtol=0)
records=[np.stack((t,x,field,first,second),axis=1)[r==v] for v in (1.25,.8)]
assert all(len(a)==121 for a in records)

def ring(x,y,r,ratio,c,w,phi=0):
    a=np.linspace(0,2*pi,140)
    u=r*np.cos(a)
    v=r*ratio*np.sin(a)
    path(list(zip(x+cos(phi)*u-sin(phi)*v,y+sin(phi)*u+cos(phi)*v)),c,w)

def core(x,y,r,c):
    glow(x,y,r*3.3,c,.19)
    for i in range(4):
        circle(x,y,r*(1.22+i*.28),None,shade(BG,c,.49-i*.11),2)
    orb(x,y,r,c)
    circle(x,y,r,None,shade(c,W,.45),2)

def gravity(f):
    start('Can waves pull each other closer?')
    i=int(round(f*95))*8
    txt(480,184,'Distance between centers',34,M,False)
    txt(480,245,f'{dist[i]:.3f}',77,W)
    y=414
    L=125+30*710/200*left[i]
    R0=835+30*710/200*right[i]
    for origin,p,c in [(125,L,C),(835,R0,A)]:
        circle(origin,y,62,None,shade(D,c,.58),3)
        for k in range(1,6):
            s=origin+(p-origin)*k/6
            circle(s,y,4+k,shade(D,c,.16*k))
        core(p,y,62,c)
    arrow(L+77,y,463,y,W,6,18)
    arrow(R0-77,y,497,y,W,6,18)
    txt(480,568,f'Time {i}     •     Motion enlarged 30×',35,M)
    txt(480,631,'How the pull fades with distance',37,W)
    txt(258,697,'2.000',61,M)
    txt(702,697,f'{exponent:.3f}',61,C)
    txt(258,751,'Inverse-square law',34,M,False)
    txt(702,751,'Fitted exponent',34,C,False)
    end('The gap shrinks from 200 to 195.859.\nThe fit uses 7 distances from 200 to 320.')

def needle(x,y,value,c):
    # One turn = 60 units of signed elapsed-time offset.
    glow(x,y,112,c,.58)
    circle(x,y,65,shade(BG,c,.1),c,4)
    for j in range(12):
        a=j*pi/6
        line(x+sin(a)*48,y-cos(a)*48,x+sin(a)*57,y-cos(a)*57,M,3)
    line(x,y,x,y-49,D,5)
    a=2*pi*value/60
    line(x,y,x+sin(a)*48,y-cos(a)*48,c,8)
    circle(x,y,9,W,c,2)
    circle(x,y-60,4,W)

def pulse(f):
    start('What stays after a pulse passes?')
    i=int(round(f*120))
    txt(480,163,f'Two 1D simulations   •   Lab time {int(records[0][i,0])}',34,M)
    for n,(ratio,series,c,title) in enumerate(zip(
          (1.25,.8),records,(C,A),('Higher\nfield','Lower\nfield'))):
        tau,px,bg,v1,v2=series[i]
        base=[314,560][n]
        xs=np.arange(37,924,2)
        z=(xs-480)*340/886
        def height(z):return base-347*(wave(z,tau,ratio)-1)
        ys=height(z)
        # The luminous edge follows the single incident profile. A soft
        # ribbon makes the finite moving wave easy to see on a phone.
        crest=480+(sqrt(.95)*tau-128)*886/340
        glow(crest,height(sqrt(.95)*tau-128),121,c,.29)
        for j in range(6):
            a=1-j/6
            path(list(zip(xs,base+(ys-base)*a)),shade(BG,c,.42-.055*j),3)
        points=list(zip(xs,ys))
        path(points,shade(BG,c,.42),14)
        path(points,c,7)
        path(points,W,2)
        cx,cy=480+px*886/340,base-347*(bg-1)
        glow(cx,cy,67,c,.68)
        circle(cx,cy,15,W,BG,3)
        txt(480,[424,714][n],title,36,c)
        for k,v in enumerate([v1,v2]):
            p=[278,828][k]
            center=[424,714][n]
            needle(p-169,center,v,c)
            txt(p,center-30,f'Clock {k+1}',33,M,False)
            txt(p,center+20,f'{v:+.3f}'.replace('-','−') if abs(v)>=.0005 else '0.000',50,c)
    end('Once the pulse passes, both clocks\nkeep their gain or loss relative to lab time.')

def beam(points,c):
    for w,a in ((30,.12),(18,.31),(11,.55),(7,.98)):
        path(points,shade(BG,c,a),w)
    path(points,W,2)
    x,y=points[-1]
    glow(x,y,63,c,.84)
    circle(x,y,11,c)
    circle(x,y,6,W)

def lightpaths(f):
    start('Would this gravity bend light?')
    xc,yc,b=372,509,214
    def bent(x):return yc-b+.14*(hypot(x-xc,b)+(x-xc))
    for r in [270,228,187,150,121,98]:
        circle(xc,yc,r,None,shade(BG,V,.12+.42*(1-r/270)),2)
    glow(xc,yc,259,V,.28)
    ring(xc,yc,131,.33,shade(D,V,.68),4,-.22)
    orb(xc,yc,86,V)
    circle(xc,yc,86,None,shade(V,W,.46),3)
    a=np.linspace(0,pi,110)
    u=131*np.cos(a)
    v=131*.33*np.sin(a)
    path(list(zip(xc+cos(.22)*u+sin(.22)*v,yc-sin(.22)*u+cos(.22)*v)),shade(V,W,.52),4)
    txt(xc,645,'Mass',37,W)
    # Fixed faint guides for the predicted paths. Bright tips animate
    # the same horizontal extent on their respective analytic paths.
    x=42+866*f
    for color,fun in [(A,bent),(C,lambda x:yc-b)]:
        for j in range(41,900,24):
            if j < x: continue
            line(j,fun(j),j+11,fun(j+11),shade(BG,color,.47),3)
    for c,fun in [(A,bent),(C,lambda x:yc-b)]:
        beam([(u,fun(u)) for u in np.linspace(42,x,171)],c)
    txt(690,190,'Scalar model',42,C)
    txt(690,242,'Zero deflection',35,W,False)
    txt(726,530,'General relativity',41,A)
    txt(726,585,'Bends toward mass',35,W,False)
    txt(480,734,'Analytic paths   •   Bending exaggerated',34,M)
    end('The neutral ray stays straight.\nThis model misses gravitational lensing.')

def optimize(stem):
    # Pillow can use transparency on unchanged pixels if the frame palette
    # has a spare slot. Rebuild the shared palette indices without dithering.
    # Commit the smaller file only after a frame-for-frame RGB comparison.
    file=BASE/'story'/(stem+'.gif')
    im=Image.open(file)
    pal=np.array(im.getpalette(),dtype=np.uint32).reshape(-1,3)
    lut=np.zeros(2**24,dtype='uint8')
    lut[pal@[65536,256,1]]=np.arange(len(pal))
    parts=[];durations=[]
    for frame_i in ImageSequence.Iterator(im):
        a=np.array(frame_i.convert('RGB'),dtype='uint32')
        part=Image.fromarray(lut[(a[:,:,0]<<16)+(a[:,:,1]<<8)+a[:,:,2]])
        part.putpalette(pal.astype('uint8').tobytes())
        parts.append(part)
        durations.append(frame_i.info['duration'])
    from io import BytesIO
    stream=BytesIO()
    parts[0].save(stream,'GIF',save_all=True,append_images=parts[1:],
                  duration=durations,loop=0,optimize=True,disposal=1)
    z=Image.open(stream)
    if z.n_frames!=len(parts):return
    for n,a in enumerate(ImageSequence.Iterator(z)):
        im.seek(n)
        if (a.info['duration']!=durations[n] or
            ImageChops.difference(im.convert('RGB'),a.convert('RGB')).getbbox()):
            return
    im.close()
    if len(stream.getvalue())<file.stat().st_size:
        file.write_bytes(stream.getvalue())
        print('Lossless',file.name,file.stat().st_size,flush=True)

if __name__=='__main__':
    animate('gravity',gravity,n=96,ms=80)
    animate('pulse',pulse,n=121,ms=60)
    animate('light',lightpaths,n=80,ms=85)
    for name in ['gravity','pulse','light']: optimize(name)
