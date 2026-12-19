"""Rebuild the R462 poster and animation using Pillow and the Python standard library."""
from pathlib import Path
from statistics import median, mean
from functools import lru_cache
from hashlib import sha256
from os import getenv
import csv
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageStat

here=Path(__file__).resolve().parent
source=here.parents[2]/'round462'/'entropy'
steps=range(0,401,5)
BG='#fcfaf5'; N='#122f42'; T='#087f76'; R='#ba4c2c'
grid='#c3d0ce'; gray='#405966'; shade='#e8eee8'
W,H,S=1024,1024,2

def data(name,rule):
    file=source/(name+'_traces.csv')
    print(file.name,sha256(file.read_bytes()).hexdigest())
    with file.open() as stream:
        rows={(int(z['seed']),int(z['t'])):z for z in csv.DictReader(stream)
              if z['rule']==rule and float(z['dt'])==.05 and z['t'].isdigit()}
    assert len(rows)==648
    out={}
    for field in ('ipr','S','spatial'):
        single=[[float(rows[i,t][field])-float(rows[i,0][field]) for t in steps]
                for i in range(1,9)]
        path=[median(v) for v in zip(*single)]
        late=median(mean(row[60:]) for row in single)
        out[field]=path,late
        print(rule,field,min(path),max(path),late)
        if rule=='orig' and field!='spatial':
            assert all(v>0 for row in single for v in row[60:])
    return out
orig=data('flat','orig')
linear=data('linear','linear')
assert [round(a[f][1],3) for f in ('ipr','S') for a in (orig,linear)]==[.458,.428,2.548,.014]

@lru_cache(None)
def font(size,style):
    face={'serif':'Georgia','bold':'Arial Bold','regular':'Arial'}[style]
    return ImageFont.truetype(str(Path(getenv('FONTS','/System/Library/Fonts/Supplemental'))/(face+'.ttf')),S*size)

def label(x,y,value,size,col=N,style='bold',align='lm'):
    p=(x*S,y*S)
    f=font(size,style)
    box=d.textbbox(p,value,font=f,anchor=align)
    assert min(box[:2])>0 and box[2]<W*S and box[3]<H*S,(value,box)
    d.text(p,value,font=f,fill=col,anchor=align)

def line(x,y,u,v,col=grid,width=2):
    d.line((S*x,S*y,S*u,S*v),fill=col,width=S*width)

def mark(x,y,c,r=9):
    if c==T:
        d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=c)
    else:
        d.polygon([(S*x,S*(y-r-2)),(S*(x+r+2),S*y),(S*x,S*(y+r+2)),(S*(x-r-2),S*y)],fill=c)

def render(i):
    global d
    frame=Image.new('RGB',(W*S,H*S),BG)
    d=ImageDraw.Draw(frame)
    label(44,57,'Energy concentrates in both models',53,N,'serif')
    label(46,119,'Only the nonlinear rule raises typicality sharply.',37,gray,'regular')
    line(44,162,980,162)
    for x,v,c in [(72,'Nonlinear rule',T),(397,'Linear control',R)]:
        line(x-25,206,x+25,206,c,6)
        mark(x,206,c,10)
        label(x+39,206,v,34,c)
    label(976,206,f'Time  {steps[i]:3d}',34,N,'bold','rm')

    def x(j):return 118+7.55*j
    for field,top,hi,lo,ticks,title in [
            ('ipr',318,.615,-.015,[0,.2,.4,.6],'Spatial energy concentration'),
            ('S',649,2.8,-.4,[0,1,2],'Momentum typicality')]:
        label(45,top-55,title,38)
        label(976,top-55,'Late change',30,gray,'regular','rm')
        def y(v):return top+196*(hi-v)/(hi-lo)
        d.rectangle((S*x(60),S*top,S*x(80),S*(top+196)),fill=shade)
        for tick in ticks:
            line(x(0),y(tick),x(80),y(tick),gray if tick==0 else grid,2)
            label(91,y(tick),str(tick),30,gray,'regular','rm')
        for j in range(0,81,20):
            label(x(j),top+229,str(steps[j]),29,gray,'regular','mm')
        line(x(i),top,x(i),top+196,gray,2)
        for j,(model,col) in enumerate(((linear,R),(orig,T))):
            path,late=model[field]
            pts=[(x(k)*S,y(v)*S) for k,v in enumerate(path[:i+1])]
            d.line(pts,fill=col,width=S*6,joint='curve')
            mark(x(i),y(path[i]),col,9 if i else 12-j*5)
            row=top+146-j*88
            mark(786,row,col,10)
            label(976,row,f'{late:+.3f}',45,col,'bold','rm')
    line(44,908,980,908)
    label(45,941,'Median change from the start across 8 runs.',31,gray,'regular')
    label(45,978,'Shading marks the late window, times 300–400.',31,gray,'regular')
    return frame.resize((W,H),Image.Resampling.LANCZOS)

poster=render(80)
poster.save(here/'entropy.png')
# Group colors by a five-bit grid, keeping the most frequent exact shade.
rgb={}
for count,color in sorted(poster.getcolors(maxcolors=2**24),reverse=True):
    rgb.setdefault(tuple(v>>3 for v in color),color)
palette=Image.new('P',(1,1))
palette.putpalette([v for c in list(rgb.values())[:255] for v in c])
def reduce(frame):
    return frame.quantize(palette=palette,dither=Image.Dither.NONE)
frames=[reduce(render(i)) for i in range(80)]+[reduce(poster)]
duration=[550]+[80]*79+[1850]
gif=here/'entropy.gif'
frames[0].save(gif,save_all=True,append_images=frames[1:],loop=0,
               duration=duration,disposal=1,optimize=False)
assert gif.stat().st_size<5000000
with Image.open(gif) as decoded:
    assert decoded.info['loop']==0 and decoded.n_frames==81
    for i,frame in enumerate(frames):
        decoded.seek(i)
        assert decoded.info['duration']==duration[i]
        assert not ImageChops.difference(frame.convert('RGB'),decoded.convert('RGB')).getbbox()
    err=ImageStat.Stat(ImageChops.difference(poster,decoded.convert('RGB'))).mean
    print('checked all frames, duration (ms), bytes, mean poster RGB errors',decoded.n_frames,sum(duration),gif.stat().st_size,err)
    assert max(err)<1
