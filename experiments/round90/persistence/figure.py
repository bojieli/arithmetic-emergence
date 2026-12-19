from pathlib import Path
from math import floor,ceil
from html import escape
import json,sys
base=Path(__file__).resolve().parent

def data(small):
    d=base/'../../round88/focus' if small else base
    if (d/'results.json').is_file():
        cases=json.loads((d/'cases.json').read_text());out=json.loads((d/'results.json').read_text())
        return [next(y['rows'] for y in out if cases[y['i']]['width']==9.5 and cases[y['i']]['amp']==amp) for amp in (.2,60)]
    import importlib.util
    spec=importlib.util.spec_from_file_location('reduce',d/'run.py');module=importlib.util.module_from_spec(spec)
    import os
    os.chdir(d)
    spec.loader.exec_module(module)
    return [module.score(i,module.cases[i])['rows'] for i in ([8,12] if small else [4,6])]
small='--short' in sys.argv
series=data(small)
T=series[0][-1]['t']
assert series[1][-1]['t']==T
ink='#15384a';muted='#3f6171';teal='#087466';orange='#b64f26'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="699" viewBox="0 0 1120 699"><rect width="1120" height="699" fill="#f3f7fa" rx="20"/>']
def txt(x,y,s,size=21,color=ink,align='start',bold=False):
    svg.append(f'<text x="{x}" y="{y}" font-family="Arial" text-anchor="{align}" font-weight="{700 if bold else 400}" font-size="{size}" fill="{color}">{escape(str(s))}</text>')
def line(x,y,a,b,color,width=1,dash=''):
    svg.append(f'<path d="M{x} {y}L{a} {b}" fill="none" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash or "none"}"/>')
txt(38,56,'Does the moving wave stay localized?',38,ink,bold=True)
txt(38,98,'Both packets start with width 9.5. Dashes mark the previous time limit.' if not small else 'Both packets start with the same shape, width and direction of motion.',25,muted)
for x,c,label in [(160,orange,'Weak launch, amplitude 0.2'),(620,teal,'Strong launch, amplitude 60')]:
    line(x,144,x+49,144,c,6);txt(x+63,152,label,24)
for panel in (0,1):
    x=97+panel*548;w=426;bottom=478;top=229
    key='rad_rel' if panel==0 else 'E'
    curves=[[(z['t'],z[key]/a[0][key]) for z in a] for a in series]
    if panel==0:
        title='Transverse width / initial width'
        y0=.5;y1=max(2,ceil(max(y for a in curves for t,y in a)*2)/2)
        ticks=[y0+i*.5 for i in range(1+round((y1-y0)*2))]
    else:
        title='Energy excess / initial excess'
        y0=min(-2,floor(min(y for a in curves for t,y in a)));y1=max(1.5,ceil(max(y for a in curves for t,y in a)*2)/2)
        ticks=list(range(int(y0),floor(y1)+1))
    X=lambda t:x+t*w/T
    Y=lambda v:bottom-(v-y0)*(bottom-top)/(y1-y0)
    txt(x+w/2,203,title,25,ink,'middle',True)
    for n in ticks:
        highlight=(n==(1 if panel==0 else 0))
        line(x,Y(n),x+w,Y(n),muted if highlight else '#c7d5df',2 if highlight else 1)
        txt(x-13,Y(n)+7,f'{n:g}',20,muted,'end')
    for t in [0,T/4,T/2,3*T/4,T]:
        line(X(t),bottom,X(t),bottom+6,muted,1.5)
        txt(X(t),bottom+32,f'{t:g}',20,muted,'middle')
    line(x,bottom,x+w,bottom,muted,1.3)
    if not small:line(X(T/2),top,X(T/2),bottom,muted,1.5,'6 6')
    for i,a in enumerate(curves):
        color=(orange,teal)[i]
        coords=' '.join(f'{X(t):.2f},{Y(v):.2f}' for t,v in a)
        svg.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-linejoin="round" stroke-width="{3 if i==0 else 3.5}"/>')
        svg.append(f'<circle cx="{X(T)}" cy="{Y(a[-1][1])}" r="4" fill="{color}"/>')
    txt(x+w/2,548,'Model time',21,muted,'middle')
txt(38,596,'Width uses only local differences among the five counter values.',23,ink)
txt(38,630,'Energy excess compares the full field with the unperturbed oscillation.',23,ink)
if not small:txt(38,668,'Both widths of the strong packet exceeded 1.25 times their initial values.',23,ink,bold=True)
svg.append('</svg>')
(base/('preview.svg' if small else 'focus.svg')).write_text(''.join(svg))
