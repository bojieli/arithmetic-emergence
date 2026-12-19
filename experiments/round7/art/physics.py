"""Generate article figures from the original numerical results. Python 3.9+."""
from pathlib import Path
from html import escape
import math,json
root=Path(__file__).resolve().parent
ink='#18324a';teal='#00756a';rust='#ad4829';bg='#f2f6f6';grid='#c8d8d9'
def load(name):return json.loads((root.parent/name/'results.json').read_text())
def label(x,y,s,size=24,c=ink,b=False,anchor='start'):
    assert size>=23
    out.append(f'<text x="{x}" y="{y}" font-weight="{700 if b else 400}" font-size="{size}" text-anchor="{anchor}" fill="{c}">{escape(s)}</text>')
def line(x,y,x2,y2,c=grid,w=2):
    out.append(f'<path d="M{x},{y} L{x2},{y2}" stroke="{c}" stroke-width="{w}" fill="none"/>')
def begin(title,subtitle):
    global out
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="500" viewBox="0 0 1200 500" font-family="Arial, sans-serif" role="img"><title>{escape(title)}</title><desc>{escape(subtitle)}</desc><rect width="1200" height="500" fill="{bg}"/>']
    label(36,49,title,35,b=True)
    label(37,88,subtitle,24)
def finish(name):
    (root/(name+'.svg')).write_text('\n'.join(out+['</svg>'])+'\n')
def dot(x,y,c):
    if c==teal:shape=f'circle cx="{x}" cy="{y}" r="8"'
    elif c==rust:shape=f'rect x="{x-8}" y="{y-8}" width="16" height="16"'
    else:shape=f'path d="M{x},{y-10}l10,10 -10,10 -10,-10Z"'
    out.append(f'<{shape} fill="{c}" stroke="{bg}" stroke-width="2"/>')
def series(points,c):
    for a,b in zip(points,points[1:]):line(*a,*b,c,4)
    for x,y in points:dot(x,y,c)
def key(x,y,c,name):
    line(x,y-8,x+38,y-8,c,4)
    dot(x+19,y-8,c)
    label(x+49,y,name,23,c,True)
def axis(x,x2,y,y2,ticks,cols):
    for t,name in ticks:
        line(x-7,t,x2+7,t)
        label(x-18,t+8,name,23,anchor='end')
    for t,name in cols:
        line(t,y2,t,y2+6,ink)
        label(t,y2+34,str(name),23,anchor='middle')
def clock():
    d=load('breather')
    rows=[r for r in d['summary'] if r['omega']==.8 and not r['flat']]
    assert [r['ell'] for r in rows]==[1,.5,.25,.125]
    begin('A smaller oscillating pulse tracks proper time more closely',
          f"Absolute differences in elapsed time on a log scale. The point clock reads {d['point_tau']:.5f} time units.")
    key(168,133,rust,'Internal clock vs. point clock')
    key(645,133,teal,'Internal clock vs. centroid path')
    X=[184,449,714,979]
    Y=lambda y:170-44*math.log10(y)
    axis(X[0],X[-1],170,406,[(Y(10**i),f'{10**i:.{-i}f}') for i in (0,-1,-2,-3,-4,-5)],list(zip(X,['1','1/2','1/4','1/8'])))
    for field,c in [('error',rust),('centroid_tau',teal)]:
        a=[abs(r[field]) if c==rust else abs(r['clock']-r[field]) for r in rows]
        series([(x,Y(v)) for x,v in zip(X,a)],c)
        label(X[-1]+20,Y(a[-1])+8,f'{a[-1]:.6f}',24,c,True)
    label(580,481,'Pulse width',24,b=True,anchor='middle')
    finish('clock')
def folds():
    d=load('ambiguity')
    rows=[r for r in d if r['n']==max(x['n'] for x in d)]
    assert [r['k'] for r in rows]==[1,2,4]
    begin('Equal point travel times can hide different reflections',
          'Each profile repeats across the same interval. Launch speed is 0.4 and the scattering probe has mass 1.')
    label(37,147,'Folds',25,b=True)
    label(145,147,'Point transit time',25,b=True)
    label(685,147,'Reflected power',25,b=True)
    for x,hi,ticks in [(145,60,[0,20,40,60]),(685,50,[0,25,50])]:
        for tick in ticks:
            pos=x+355*tick/hi
            line(pos,169,pos,410)
            label(pos,444,str(tick)+('%' if hi==50 else ''),23,anchor='middle')
    for r,y in zip(rows,[205,286,367]):
        k=r['k'];time=r['point'][1]
        power=100*next(x['power'] for x in r['spectrum'] if x['m']==1)
        label(66,y+9,str(k),28,b=True,anchor='middle')
        for x,val,hi,c,txt in [(145,time,60,teal,f'{time:.4f}'),(685,power,50,rust,f'{power:.3f}%')]:
            x2=x+355*val/hi
            line(x,y,x2,y,c,12)
            dot(x2,y,c)
            line(x2+13,y,x2+125,y,bg,28)
            label(x2+16,y+8,txt,24,c,True)
    finish('folds')
def feedback():
    d=load('combined')
    groups=[[r for r in d if r['I']==.07 and r['eps']==eps] for eps in (0,1e-5)]
    assert all([r['R'] for r in g]==[16,32,64,96] for g in groups)
    begin('The pulse delay persists as wave errors shrink',
          'Timing differences from the initial static predictions. The wave panel uses a logarithmic scale.')
    label(38,139,'Pulse centroid vs. point trajectory',26,b=True)
    label(649,139,'Wave peaks vs. optical time',26,b=True)
    key(52,179,teal,'No feedback')
    key(290,179,rust,'Feedback 0.00001')
    key(628,179,teal,'W late')
    key(755,179,rust,'Y early')
    label(924,179,'Feedback 0.00001',23)
    for left in (True,False):
        x0=110 if left else 745
        X=[x0+5*(r-16) for r in [16,32,64,96]]
        if left:
            Y=lambda t:395-180*t
            ticks=[(Y(v),f'{v:g}') for v in (0,.25,.5,.75,1)]
            fields=[(groups[0],'centroid','point'),(groups[1],'centroid','point')]
        else:
            Y=lambda t:220-65*math.log10(abs(t)/.25)
            ticks=[(Y(v),f'{v:g}') for v in (.25,.05,.01,.002,.0005)]
            fields=[(groups[1],'W','optical'),(groups[1],'Y','optical')]
        axis(X[0],X[-1],210,395,ticks,list(zip(X,[16,32,64,96])))
        if left:line(X[0],Y(0),X[-1],Y(0),ink,2)
        for (rows,val,pred),c in zip(fields,[teal,rust]):
            points=[(x,Y(r[val]-r[pred])) for x,r in zip(X,rows)]
            series(points,c)
        label(x0+200,478,'Grid cells per unit length',23,b=True,anchor='middle')
    finish('feedback')
def speeds():
    d=load('waves')
    begin('Grid refinement needs finer arithmetic too',
          f"Absolute transit error against the clock prediction of {d['clock_prediction']:.5f} time units. Vertical scale is logarithmic.")
    key(100,135,teal,'Growing precision')
    key(474,135,ink,'5 bits for half-rate')
    key(861,135,rust,'9-bit field values')
    X=lambda m:150+162*(math.log2(m)-2)
    Y=lambda t:238-40*math.log10(t)
    axis(X(4),X(128),158,403,[(Y(10**t),f'{10**t:g}') for t in (1,0,-1,-2,-3,-4)],[(X(r['m']),r['m']) for r in d['refinement']])
    for name,c in [('refinement',teal),('fixed',rust),('coarse_lapse',ink)]:
        rows=d[name];points=[(X(r['m']),Y(abs(r['error']))) for r in rows]
        series(points,c)
        x,y=points[-1]
        label(x+21,y+8,f"{abs(rows[-1]['error']):.6f}",24,c,True)
    label(555,481,'Grid cells per unit length',24,b=True,anchor='middle')
    finish('speeds')
if __name__=='__main__':
    clock();folds();feedback();speeds()
