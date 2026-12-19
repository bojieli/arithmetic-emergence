from plot import *
v=json.loads(Path('results.json').read_text())
from statistics import mean
text(72,79,'Does a moving packet remain concentrated for longer?',ink,45,700)
text(72,144,'R = 20, phase gradient 0.15, 560 sites along each direction. The run lasts about four binding times.',mid,25)
key(88,213,teal,'Interacting')
key(380,213,warm,'Free')
key(620,213,violet,'Interacting, periodic boundary')
def plot(x,y,title,key0,limits):
    text(x,y-45,title,ink,27,700)
    X=lambda t:x+t*540/492
    Y=lambda value:y+460-(value-limits[0])*460/(limits[-1]-limits[0])
    for value in limits:
        line(x,Y(value),x+540,Y(value))
        text(x-15,Y(value)+7,f'{value:g}',mid,22,400,'end')
    for t in (0,123,246,369,492):
        line(X(t),y,X(t),y+460,grid,1)
        text(X(t),y+499,t,mid,22,400,'middle')
    text(x+270,y+548,'Elapsed model time',mid,23,400,'middle')
    for tag,color in [('base',teal),('free',warm),('closed',violet)]:
        w=[list(map(float,z.split())) for z in Path(f'{tag}_20_15.dat').read_text().splitlines()]
        points=[]
        for r in w:
            h=r[1:65];g=r[65:]
            value=h[59]/h[30] if key0=='W' else g[1]/w[0][31]
            points.append((X(r[0]),Y(value)))
        curve(points,color,5 if tag=='base' else 3,'7 9' if tag=='closed' else '')
plot(125,322,'Displacement along W','W',[0,50,100,150,200])
plot(866,322,'Action in moving 2R ball, relative to launch','core',[0,.25,.5,.75,1])
a=v['base_20_15'];b=v['closed_20_15']
text(72,946,f"The interacting packet travels {a['end']:.1f} sites and retains {100*a['core']:.1f}% inside the moving ball.",ink,28,700)
text(72,1006,f"With periodic boundaries it travels {b['end']:.1f} sites and retains {100*b['core']:.1f}%. Each run starts with the same gradient.",mid,24)
save('persistence')
