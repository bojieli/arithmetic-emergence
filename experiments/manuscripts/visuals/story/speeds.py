"""Story art 08–10. Run /tmp/fieldfilm/.venv/bin/python speeds.py."""
from kit import *
from pathlib import Path
import sys
import csv
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'speed'))
import simulate as sim

ROOT=Path(__file__).resolve().parents[3]


def setup_race():
    global curves, tracks, xpos, speed, origin
    shots,_,time,bonds=sim.generate()
    # Retain the original solver's entire time sampling. The visible strip
    # samples one displacement per 16 sites. No analytical pulse motion.
    x=np.arange(1500,16501,16)
    curves=shots[:,:,x]
    xpos=191+(x-1500)*719/15000
    origin=191+(sim.center-1500)*719/15000
    z=shots[:,-1,:]**2
    speed=((z@np.arange(sim.N))/z.sum(1)-sim.center)/time[-1]
    assert np.allclose(speed,[.45,1.45,.71206635,.71260801],atol=1e-6)
    # Material swatches at sixty-four evenly spaced sites in this window.
    tracks=np.asarray(bonds)[:,np.linspace(1500,16500,64,dtype=int)]


def race(t):
    start('Four pulses leave together.\nWhich ones stay together?')
    i=round(t*(sim.frames-1))
    for offset,title in [(0,'One strength per track'),(307,'Five strengths in different orders')]:
        txt(191,196+offset,title,37,W,True,'lm',720)
        txt(42,196+offset,'Speed',32,M,True,'lm')
    for j,y in enumerate([307,426,614,733]):
        col=[C,A][j%2]
        # Static numbers are final simulated centroid speeds.
        txt(42,y-25,f'{speed[j]:.2f}' if j<2 else f'{speed[j]:.5f}',36,col,True,'lm',137)
        a=curves[j,i]
        pulse=list(zip(xpos,y-75*a))
        poly([(191,y),*pulse,(910,y)],shade(BG,col,.34))
        for k,stiffness in enumerate(tracks[j]):
            tone=shade(BG,M,.32+.68*(np.sqrt(stiffness)-.45))
            rect(191+11.25*k,y+9,200+11.25*k,y+24,tone,r=2)
        for k in range(5):
            line(origin,y-82+17*k,origin,y-74+17*k,M,2)
        path(pulse,col,4)
        k=np.argmax(a)
        glow(*pulse[k],57,col,.46)
        circle(*pulse[k],7,W)
    line(45,472,915,472,D,2)
    end('The pulses nearly tie on the mixed tracks.\nBrighter tiles mean stronger links.')


def tensors():
    # R889 principal speeds, identical tensor calculation to speed/draw.py.
    lut=sim.indices(sim.G)
    a=sim.b[lut]
    d=sim.b[lut[lut[:,0]]]
    h=(a*d/(a+d)).mean(axis=0)
    w=(a/(a+d)).mean(axis=0)
    l=1/(1/(a+d)).mean(axis=0)
    tensor=np.array([[np.mean(h+l*w*w),np.mean(-h+l*w*(1-w))],
                     [np.mean(-h+l*w*(1-w)),np.mean(h+l*(1-w)**2)]])
    lam,V=np.linalg.eigh(tensor)
    s=np.sqrt(lam)
    assert abs(np.ptp(s)/np.sqrt(lam.mean())-.30650216648)<1e-8
    return [(np.full(2,.8474),V),(s,V)]


def fronts(t):
    start('Can changing the pattern\nturn a circle into an oval?')
    theta=np.linspace(0,2*np.pi,361)
    unit=np.array([np.cos(theta),np.sin(theta)])
    for i,(s,Q) in enumerate(front_data):
        col=[C,A][i]
        x,y=[243,717][i],460
        txt(x,204,['Independent lines','Shared diagonals'][i],39,col,True,'mm',430)
        for radius in [54,106,159,212]:
            circle(x,y,radius,None,D,1.4)
        for ang in [0,np.pi/2]:
            a,b=np.cos(ang)*210,np.sin(ang)*210
            line(x-a,y-b,x+a,y+b,D,1.4)
        center=np.array([x,y])[:,None]
        wave=np.diag([1,-1])@Q@np.diag(s)
        def ring(z,color,width):
            path((center+227*z*wave@unit).T,color,width)
        # Three fainter prior outlines at fixed elapsed-time offsets
        for j in [3,2,1]:
            if t>j*.16:
                ring(t-j*.16,shade(BG,col,.54-.095*j),3)
        if t>.01:
            ring(t,shade(BG,col,.34),14)
            ring(t,col,6)
            if i:
                for j in range(35):
                    ang=(j+np.linspace(0,.48,6))*2*np.pi/35
                    path((center+.8474*t*227*np.array([np.cos(ang),np.sin(ang)])).T,M,2.5)
            for m in range(2):
                dx,dy=227*t*wave[:,m]
                line(x-dx,y-dy,x+dx,y+dy,shade(BG,col,.74),3)
                for sign in [-1,1]:
                    orb(x+sign*dx,y+sign*dy,8,col)
        orb(x,y,11,W)
        if not i:
            txt(x,724,'Same speed',43,col)
        else:
            gap=100*np.ptp(s)/np.sqrt(np.mean(s*s))
            txt(x,724,f'{gap:.2f}% gap',43,col)
    end('Both fronts expand for the same time.\nOn the right, one diagonal is faster.')


def exchange():
    start('Can 125 waves agree\non one speed?')
    src=ROOT/'round1178/exchange'
    values=np.load(src/'bands.npz')
    rows=list(csv.DictReader((src/'dispersion.csv').open()))
    modes=['8_0_static_0','8_0_exchange_64']
    txt(480,194,'Each line shows a gap from the reference.',36,M)
    for i,key in enumerate(modes):
        z=values[key]
        z=(z/z[0]-1)*1e6
        check=next(x for x in rows if '_'.join(x[f] for f in ['n','varying','kind','r'])==key)
        assert len(z)==125 and abs(max(abs(z))*1e-6-float(check['maxGap']))<1e-12
        y=407+i*278; col=[C,A][i]
        txt(52,y-134,['Exchange off','Rapid exchange'][i],40,W,True,'lm',410)
        gap=max(abs(z))
        txt(912,y-134,f'Up to {gap:,.0f} ppm' if i==0 else f'Up to {gap:.2f} ppm',39,col,True,'rm',435)
        # Straight rays show relative speed differences at a common scale.
        # At the finish the vertical offset is proportional to v/v_ref − 1.
        for x in range(50,900,22):
            line(x,y,x+10,y,D,3)
        for j,delta in enumerate(np.sort(z)):
            yy=y-92*delta/33000
            line(54,y,891,yy,shade(BG,col,.35),1.3)
        for delta in np.sort(z):
            yy=y-92*delta/33000
            circle(891,yy,4,col)
        for delta in [np.min(z),np.max(z)]:
            yy=y-92*delta/33000
            line(54,y,891,yy,col,3)
            orb(891,yy,8,col)
        orb(54,y,9,W)
    end('The largest gap shrank about 8,600 times.\nBoth plots use parts per million (ppm).')


if __name__=='__main__':
    args=sys.argv[1:]
    if not args or 'propagation' in args:
        setup_race()
        animate('propagation',race,n=sim.frames,ms=70)
    if not args or 'correlations' in args:
        front_data=tensors()
        animate('correlations',fronts,n=81,ms=80)
    if not args or 'exchange' in args:
        exchange()
        save('exchange')
