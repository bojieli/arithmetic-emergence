from variation import *
from math import log10
from xml.sax.saxutils import escape
c0='#19324A';muted='#567080';grid='#D0DCE1';paper='#F6F9F8';g='#02756A';b='#AE462C';q='#6747A6'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1340" height="740" viewBox="0 0 1340 740" role="img" aria-labelledby="title desc">',
'<title id="title">A fitted trajectory can conceal an inaccurate clock</title>',
'<desc id="desc">The translated clock fails the delay comparison, but a trajectory fitted after observation matches its terminal delay. Independent checks of local phase derivatives reveal the manipulation. Only the boost passes at all times.</desc>',
'<rect width="1340" height="740" fill="'+paper+'"/>']
def line(x,y,X,Y,color=grid,width=1,dash=''):
    svg.append(f'<path d="M{x} {y} L{X} {Y}" fill="none" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash or "none"}"/>')
def txt(x,y,t,color=c0,size=22,bold=False,anchor='start'):
    t=escape(str(t))
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}" text-anchor="{anchor}">{t}</text>')
txt(48,59,'A fitted trajectory can conceal an inaccurate clock',size=40,bold=True)
txt(49,101,'Free 3D wave  ·  d = 8  ·  L = 120  ·  nominal speed 0.20  ·  fixed stationary calibration',muted,24)
txt(95,216,'Measured delay / predicted delay',size=27,bold=True)
txt(766,216,'Largest phase derivative error',size=27,bold=True)
txt(95,248,'The fitted curve matches at the end.',muted)
txt(766,248,'The fitted curve misses at every sample.',muted)
bottom=590;top=278;width=508
def ratio(y):return bottom-(bottom-top)*(y-.9)/.35
def discrepancy(y):return bottom-(bottom-top)*(log10(y)+4)/4.5
def frame(x0,yfun,yticks,labels):
    hi,lo=(yfun(1.05),yfun(.95))if x0==95 else (yfun(.05),bottom)
    svg.append(f'<rect x="{x0}" y="{hi:.2f}" width="{width}" height="{lo-hi:.2f}" fill="#D8EDE6"/>')
    for y,t in zip(yticks,labels):
        c=yfun(y)
        line(x0,c,x0+width,c,grid if y!=1 else muted,1)
        txt(x0-14,c+7,t,muted,20,anchor='end')
    for t in (0,2,4,6,8,9.9):
        u=x0+width*t/9.9
        line(u,top,u,bottom)
        txt(u,bottom+29,str(t),muted,20,anchor='middle')
    line(x0,bottom,x0+width,bottom,muted)
    line(x0,top,x0,bottom,muted)
    txt(x0+width/2,bottom+60,'Elapsed laboratory time',muted,22,anchor='middle')
frame(95,ratio,[.9,.95,1,1.05,1.1,1.15,1.2,1.25],['.90','.95','1','1.05','1.10','1.15','1.20','1.25'])
frame(766,discrepancy,[.0001,.001,.01,.05,.1,1,3],['0.01%','0.1%','1%','5%','10%','100%','300%'])
txt(50,706,'Shaded regions mark the 5% cutoffs. Right panel uses a logarithmic scale relative to each motion effect.',muted,22)
def trace(x0,yfun,values,offset,col,dash):
    pts=[(x0+width*(j+offset)/99,yfun(y))for j,y in enumerate(values)]
    xy=' '.join(f'{x:.2f},{y:.2f}'for x,y in pts)
    svg.append(f'<polyline fill="none" stroke="{col}" stroke-width="4" points="{xy}" stroke-dasharray="{dash or "none"}" stroke-linecap="round" stroke-linejoin="round"/>')
    x,y=pts[-1];svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="5.5" fill="{col}"/>')
cases=jobs(4);n=list(cases)[0]
s=prepare(cases[n],row_data(cases[n],n,True))
d=json.load(open('variationfree.json'));a=json.load(open('covectorfree.json'))
for x,mode,curve,label,col,dash in [(49,'boost','straight','Boost',g,''),(262,'shift','straight','Translation',b,'12 7'),(560,'shift','fit','Translation with a fitted bend',q,'3 6')]:
    line(x,150,x+60,150,col,5,dash);txt(x+74,158,label,col,24,True)
    n='d8L120'+mode+'p200g0';c=cases[n];obs=row_data(c,n,True)
    launch=estimate('complex',c['h'],*obs[294][:2])
    amp=0 if curve=='straight'else d[n]['adversary']['bend']
    pos=[launch['x']+launch['v']*j/10+amp*F['bend'][j]for j in range(100)]
    age=measured(c,obs,s,pos,linear)['blind']
    duration=[(j/10-age[j])/(j/10-path_age(pos,j))for j in range(1,100)]
    err=[max(map(abs,z))for z in a[n][curve]['canonical']['history']]
    trace(95,ratio,duration,1,col,dash);trace(766,discrepancy,err,0,col,dash)
svg.append('</svg>')
Path('timing.svg').write_text('\n'.join(svg))
