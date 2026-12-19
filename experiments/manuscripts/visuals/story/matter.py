"""Render 12–14 using the archival formation series and a verified R462 replay.

Formation compares matched initial fields, t=0..4000 in 50-unit steps. Colors
are fixed across both panels. Spark positions are fixed visualization samples,
not simulated particles. Energy in the white sphere is a 3D shell sum.
Survival uses the same radial launch and long records as ../matter/render.py.
Indices are illuminated fraction marks, not simulated pixel intensities.
Entropy is a separate experiment, one periodic line, seed 1, dt=.05. Rebuild
the spatial energy for both cases and verify against the per-time statistics
used in ../entropy/draw.py. Shares r0,r1,r2 refer to kinetic energy after
subtracting the two constrained momentum projections. No spatial entropy,
permanent binding or thermodynamic irreversibility is inferred.
"""
from kit import *
import kit as g
from pathlib import Path
import numpy as np
import csv,subprocess,sys
from PIL import ImageColor,Image
from functools import lru_cache

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
def read_cloud(name):
    base=HERE.parent/'matter'
    samples=np.loadtxt(base/(name+'.txt'))
    shells=np.fromfile(base/(name+'.f64'),'<f8').reshape(81,300)
    assert shells.min()>=0 and np.array_equal(samples[:,0],np.arange(81)*50)
    np.testing.assert_allclose(shells.cumsum(1)[:,[49,99,149]],samples[:,1:4],atol=6e-11,rtol=0)
    return samples[:,1],shells/(4*np.pi*np.arange(1,301)**2)
clouds=[read_cloud(m) for m in ('original','linear')]
def survival_data():
    a,b=(np.loadtxt(ROOT/p/'gaussian_1e-05_.05.txt') for p in ('round654/formation','round661/gaussian'))
    np.testing.assert_array_equal(a[::10],b[:2001])
    np.testing.assert_allclose(clouds[0][0][::10],a[:9,5]*4*np.pi,atol=6e-11,rtol=0)
    ref=np.median(a[60:81,6])
    ans=a[-200:,6].mean()/ref,b[-20:,6].mean()/ref
    np.testing.assert_allclose(ans,[.993247601,.783340240],atol=1e-9,rtol=0)
    return ans
@lru_cache(None)
def entropy_data():
    root=ROOT/'round462'/'entropy'
    # The checked-in R462 driver computes all sector and site energies, but
    # returns only statistics. Expose the local array before its reductions.
    src=(root/'run.py').read_text().split('rows=[]; traces=[]')[0]
    src=src.replace('    return out','    out["sites"]=e\n    return out').replace('case=sys.argv[1] if len(sys.argv)>1 else "base"','case="flat"')
    out=[]
    for name,rule,code in [('flat','orig','0'),('linear','linear','2')]:
        ns={}
        exec(compile(src,str(root/'run.py'),'exec'),ns)
        ns['case']=name
        raw=subprocess.check_output([str(root/'evolve'),'.05',code],input=ns['init'](1).tobytes())
        u=np.frombuffer(raw,float).reshape(84,2,128,5,5)[:81]
        stats=ns['stats'](u[:,0],u[:,1],False)
        with (root/(name+'_traces.csv')).open() as stream:
            trace=[r for r in csv.DictReader(stream) if float(r['dt'])==.05 and r['rule']==rule and r['seed']=='1' and r['t'].isdigit()]
        assert [int(r['t']) for r in trace]==list(range(0,401,5))
        for k in ('peak','ipr','r0','r1','r2','S','energy'):
            np.testing.assert_allclose(stats[k],[float(r[k]) for r in trace],rtol=1e-6,atol=1e-8)
        shares=np.stack([stats[k] for k in ['r0','r1','r2']],axis=1)
        out.append((stats['sites']/.001,shares))
        print('Seed 1',name,'final shares',shares[-1],'peak',stats['peak'][-1],'change in S',stats['S'][-1]-stats['S'][0])
    return out
# Symmetric samples of one circular slice, tapered only beyond the displayed core.
@lru_cache(None)
def cloud_grid():
    r=np.arange(420)-209.5
    dist=np.hypot(r[:,None],r[None,:])
    rng=np.random.default_rng(654)
    # Fixed sampling marks pick up their brightness from the density.
    texture=np.ones_like(dist)
    y,x=rng.integers(2,417,(2,3600))
    bright=rng.uniform(.18,1.9,len(x))
    for j,k,s in [(0,0,1),(1,0,.48),(-1,0,.48),(0,1,.48),(0,-1,.48)]:
        texture[y+j,x+k]+=bright*s
    return dist,texture
def cloud(cx,cy,v,c):
    dist,texture=cloud_grid()
    density=np.interp(dist/1.77,np.arange(1,301),v)
    z=np.arcsinh(density/1.5e-6)/6.7
    z*=np.clip((210-dist)/53,0,1)
    z=np.minimum(1,z*texture)
    gradient=('#000000','#03233d','#027a97','#16c4cd','#75f5db','#f6fff6') if c==C else ('#000000','#351a09','#964115','#fb8a28','#ffd686','#fff7df')
    table=np.array([rgb(k) for k in gradient])
    ramp=np.uint8(np.stack([np.interp(np.arange(128)/127,[0,.12,.30,.51,.74,1],row) for row in table.T],1))
    raw=Image.fromarray(ramp[np.rint(z*127).astype(int)])
    pos=((cx-210)*g.S,(cy-210)*g.S,(cx+210)*g.S,(cy+210)*g.S)
    g.im.paste(ImageChops.add(g.im.crop(pos),raw.resize((420*g.S,420*g.S),Image.Resampling.BILINEAR)),pos[:2])
    for a in range(0,360,15):
        rect0=tuple(round(u*g.S) for u in (cx-89,cy-89,cx+89,cy+89))
        g.d.arc(rect0,a,a+8,fill=W,width=2*g.S)
def formation(t):
    i=round(t*80)
    start('Can waves hold together?')
    txt(52,163,'Energy inside each circle',37,M,False,'lm')
    txt(905,163,f'Time   {i*50:,}',37,W,True,'rm')
    for (series,density),cx,c,cap in zip(clouds,[245,715],[C,A],['Interacting waves','Linear waves']):
        cloud(cx,455,density[i],c)
        txt(cx,235,cap,40,c)
        txt(cx,663,f'{series[i]:.2f}',72,c)
    # Trace the actual energy history in the comparison sphere.
    for series,c in zip([a[0] for a in clouds],[C,A]):
        curve=[(70+820*k/80,766-series[k]*4.9) for k in range(i+1)]
        if i:path(curve,c,4)
        circle(*curve[-1],5,c)

    end('The interacting waves form a bright core.\nThe linear waves spread out.')
def survival():
    start('How long does the core last?')
    txt(480,179,'Share of early core energy still inside',37,M,False)
    for cx,value,c,label in zip([248,712],survival_data(),[C,A],['10 million','100 million']):
        txt(cx,266,label,54,c)
        txt(cx,322,'time units',34,M,False)
        cy=550
        glow(cx,cy,211,c,.16)
        for k in range(100):
            a=k*np.pi/50
            amt=clamp(100*value-k)
            si,co=np.sin(a),-np.cos(a)
            line(cx+163*si,cy+163*co,cx+193*si,cy+193*co,D,7)
            if amt:line(cx+163*si,cy+163*co,cx+(163+amt*30)*si,cy+(163+amt*30)*co,c,7)
        txt(cx,cy,f'{100*value:.1f}%',79,W)
    end('A longer run reveals a slow loss.\nAbout 78% of the early energy remains.')
def entropy(t):
    i=round(t*80)
    start('Can energy cluster as motion spreads?')
    txt(45,161,'Same start for both models',36,M,False,'lm')
    txt(914,161,f'Time   {i*5}',36,W,True,'rm')
    for index,((sites,shares),c,cap) in enumerate(zip(entropy_data(),[C,A],['Interacting waves','Linear waves'])):
        y=225+281*index
        txt(45,y,cap,40,c,True,'lm')
        txt(915,y,'Energy at 128 sites',34,M,False,'rm')
        a=sites[i]
        heights=116*a/4.5
        for j,(h,v) in enumerate(zip(heights,a)):
            x=49+6.78*j
            line(x,y+133,x,y+133-h,shade(BG,c,.27+min(1,v/3)),5)
            circle(x,y+133-h,2.5,shade(c,W,min(v/4,1)))
        line(46,y+136,914,y+136,D,2)
        txt(46,y+205,'Motion in three\ninternal patterns',32,M,False,'lm')
        for j,(f,col) in enumerate(zip(shares[i],[V,R,c])):
            x=387+j*193
            # Area of each disk is proportional to its measured projected share.
            circle(x,y+205,51,None,D,2)
            if f>.001:circle(x,y+205,49*math.sqrt(f),col)
            txt(x+60,y+205,str(round(100*f))+'%',34,W,True,'lm')
    end('Both form peaks in space. Only interacting\nwaves spread motion across the patterns.')

def generate():
    survival()
    save('survival')
    animate('formation',formation,n=41,ms=150,hold=2250)
    animate('entropy',entropy,n=41,ms=150,hold=2250)
    for name in ('formation','survival','entropy'):
        with Image.open(HERE/(name+'.png')) as pic:
            assert pic.size==(960,960)
            pic.load()
        if name=='survival':continue
        file=HERE/(name+'.gif')
        with Image.open(file) as gif:
            assert gif.n_frames==41 and gif.info['loop']==0
            ms=0
            for i in range(gif.n_frames):
                gif.seek(i);gif.load()
                ms+=gif.info['duration']
            print(name,'checked',gif.n_frames,ms,file.stat().st_size)
if __name__=='__main__':generate()
