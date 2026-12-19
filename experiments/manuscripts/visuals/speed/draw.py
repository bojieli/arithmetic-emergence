"""From the project root run round408/clocks/.venv/bin/python manuscripts/visuals/speed/draw.py."""
from simulate import *
from html import escape
import math
paper,ink,teal,rust='#fcfaf5','#122f42','#087f76','#ba4c2c'
soft='#b4c3bf'
def start(title,sub):
    global items
    items=[f'<svg width="1080" height="780" viewBox="0 0 1080 780" xmlns="http://www.w3.org/2000/svg"><rect width="1080" height="780" fill="{paper}"/>']
    text(43,72,title,51,f='Georgia, serif')
    text(45,125,sub,29)
    line(45,157,1035,157,ink,2)
def text(x,y,s,size,c=ink,b=False,align='start',f='Avenir Next, sans-serif'):
    items.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-family="{f}" text-anchor="{align}" font-weight="{700 if b else 400}">{escape(str(s))}</text>')
def line(x,y,X,Y,c,w=2,d='none'):
    items.append(f'<path d="M{x},{y}L{X},{Y}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}"/>')
def dot(x,y,r,c):
    items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def ring(x,y,r,c,w=2,d='none'):
    items.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d}"/>')
def path(points,col,width,fill='none',close=False):
    xy=' '.join(f'{x:.2f},{y:.2f}'for x,y in points)
    items.append(f'<path d="M{xy}{"Z" if close else ""}" stroke-width="{width}" stroke="{col}" fill="{fill}" stroke-linejoin="round" stroke-linecap="round"/>')
def render():
    return subprocess.check_output(['rsvg-convert','-w','1080'],input=(''.join(items)+'</svg>').encode())
def propagate(i):
    start('Different bonds, matching pulses','Numerical simulation  ·  Four separate 1D lines at the same scale')
    x=np.arange(950,16651,20)
    X=210+(x-950)*825/15700
    x0=210+(center-950)*825/15700
    text(45,209,'UNIFORM BONDS',28,rust,True)
    text(1035,209,'Two fixed speeds',30,rust,True,'end')
    text(45,480,'VARYING BONDS',28,teal,True)
    text(1035,480,'Shared limit  0.71277',30,teal,True,'end')
    for irow,y in enumerate([298,398,572,672]):
        isrot=irow>=2
        color=teal if isrot else rust
        label=['0.45','1.45','Line A','Line B'][irow]
        tint='#a4d6cb' if isrot else '#efb8a8'
        text(45,y-12,label,38,color,True)
        line(210,y,1035,y,soft)
        line(x0,y-67,x0,y+10,ink,2,'6 6')
        f=u[irow,i,x]
        Y=y-67*f
        path(zip(X,Y),'none',0,tint,True)
        path(zip(X,Y),color,5)
        colors=['#bedbd6','#80bcb5','#499f98','#087f76','#124555'] if isrot else ['#e99879','#ba4c2c']
        for m,d in enumerate(chains[irow][:16]):
            rank=np.searchsorted(speeds**2,d) if isrot else irow
            line(46+9*m,y+5,53+9*m,y+5,colors[rank],12)
    line(45,706,1035,706,soft)
    text(45,753,'Tiles show the first 16 bonds. Darker means stiffer.',30)
def correlated(i):
    start('Same line statistics, different fronts','Calculated long-wave fronts  ·  Same elapsed time and scale')
    a=i/96
    for j,(x,speeds,title) in enumerate(zip([185,540,895],pairs,['Independent','Correlated','Shared diagonals'])):
        col=teal if j==0 else rust
        text(x,232,title,32,col,True,'middle')
        y=423
        (s,v)=speeds
        theta=np.linspace(0,2*np.pi,241)
        xy=np.array([np.cos(theta),np.sin(theta)])
        zoom=153
        centre=np.array([x,y])[:,None]
        front=np.diag([1,-1])@v@np.diag(s)@xy
        line(x-155,y,x+155,y,soft)
        line(x,y-155,x,y+155,soft)
        if a>.01:
            path((centre+zoom*a*front).T,'none',0,'#d8eee7' if j==0 else '#f8ded3',True)
            for q in range(2):
                vec=np.array([1,-1])*v[:,q]
                dx,dy=vec*s[q]*a*zoom
                line(x-dx,y-dy,x+dx,y+dy,col,2.5)
                for side in [1,-1]:dot(x+side*dx,y+side*dy,6,col)
            path((centre+zoom*a*front).T,col,5,'none',True)
            ring(x,y,zoom*a*.8474,ink,2.7,'7 8')
        dot(x,y,6,ink)
        gap=(s[1]-s[0])/np.sqrt((s@s)/2)
        text(x,639,f'{100*gap:.2f}%',46,col,True,'middle')
    line(45,674,1035,674,soft)
    text(45,721,'Percentages show the directional speed gap.',31,ink,True)
    text(45,760,'Dashed circle · Estimated independent speed of 0.8474.',30)
def make(name,scene):
    with tempfile.TemporaryDirectory()as tmp:
        d=Path(tmp)
        for i in range(97):
            scene(i)
            png=render()
            (d/f'{i:03}.png').write_bytes(png)
            if i==96:
                (here/(name+'.png')).write_bytes(png)
                for j in range(97,115):(d/f'{j:03}.png').write_bytes(png)
        subprocess.run(['ffmpeg','-v','error','-y','-framerate','15','-i',str(d/'%03d.png'),'-filter_complex','split[a][b];[a]palettegen=max_colors=192[p];[b][p]paletteuse=dither=none:diff_mode=rectangle','-loop','0',str(here/(name+'.gif'))],check=True)
if __name__=='__main__':
    u,labels,t,chains=generate()
    # R889 check.py, neutral limiting tensor from the R718 table.
    mul=indices(G)
    pairs=[(np.array([.8474,.8474]),np.eye(2))]
    for r in [34,0]:
        a=b[mul]
        d=b[mul[mul[:,r]]]
        h=(a*d/(a+d)).mean(axis=0)
        w=(a/(a+d)).mean(axis=0)
        l=1/(1/(a+d)).mean(axis=0)
        A=np.array([[np.mean(h+l*w*w),np.mean(-h+l*w*(1-w))],[np.mean(-h+l*w*(1-w)),np.mean(h+l*(1-w)**2)]])
        lam,v=np.linalg.eigh(A)
        s=np.sqrt(lam)
        print('shift',r,'A',A,'speeds',s,'gap',np.ptp(s)/np.sqrt(lam.mean()),flush=True)
        pairs.append((s,v))
    make('propagation',propagate)
    make('correlations',correlated)
