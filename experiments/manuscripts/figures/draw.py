"""Render from any directory with python3 manuscripts/figures/draw.py.
Requires rsvg-convert, Georgia and Avenir Next. Sources in each drawing.
"""
from pathlib import Path
from math import hypot
from html import escape
import subprocess

here=Path(__file__).resolve().parent
paper,ink,sea,clay='#fcfaf5','#122f42','#087f76','#ba4c2c'
rule='#c5d0cd'
sans='Avenir Next, sans-serif'
serif='Georgia, serif'
svg=[]
add=svg.append
def label(x,y,s,size,color=ink,align='start',bold=False,font=sans,spacing=0):
    add(f'<text x="{x}" y="{y}" text-anchor="{align}" font-weight="{700 if bold else 400}" letter-spacing="{spacing}" fill="{color}" font-family="{font}" font-size="{size}">{escape(s)}</text>')
def line(x,y,u,v,color=ink,w=3,dash=''):
    add(f'<path d="M{x},{y} L{u},{v}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{dash or "none"}"/>')
def dot(x,y,r,color,stroke='none',w=0):
    add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="{stroke}" stroke-width="{w}"/>')
def poly(points,color):
    add('<polygon points="'+' '.join(f'{x},{y}' for x,y in points)+f'" fill="{color}"/>')
def arrow(a,b,color,w=11,length=34,ratio=.62):
    x,y=a; u,v=b
    d=hypot(u-x,v-y); dx=(u-x)/d; dy=(v-y)/d
    cx,cy=u-length*dx,v-length*dy
    line(x,y,cx+dx*2,cy+dy*2,color,w)
    poly([b,(cx-length*ratio*dy,cy+length*ratio*dx),(cx+length*ratio*dy,cy-length*ratio*dx)],color)
def header(title,desc):
    svg.clear()
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900"><title>{escape(title)}</title><desc>{escape(desc)}</desc><rect width="1600" height="900" fill="{paper}"/>')
    label(80,102,title,72,font=serif)
    line(80,145,1520,145,ink,3)
def save(name):
    add('</svg>')
    path=here/(name+'.svg')
    path.write_text('\n'.join(svg)+'\n')
    subprocess.run(['rsvg-convert','-w','1600','-o',str(path.with_suffix('.png')),str(path)],check=True)
def tag(x,y,s,color=ink):
    label(x,y,s,34,color,bold=True,spacing=3)
# manuscripts/01-arithmetic.md, section 1. Right multiplication.
header('Two moves. The order matters.', 'From (0,0,0), X then Y reaches (1,1,1), while Y then X reaches (1,1,0).')
O=(800,740); A=(1250,565); B=(350,565); C=(800,390); D=(800,215)
poly([A,C,D],'#f6e3d8')
poly([O,B,C,A],'#e4efeb')
line(*A,*C,ink,3,'8 14')
line(*C,*D,ink,4,'7 13')
for a,b,color in [(O,A,clay),(A,D,clay),(O,B,sea),(B,C,sea)]:
    dx,dy=b[0]-a[0],b[1]-a[1]
    f=0.62
    line(*a,*b,color,12)
    arrow(a,(a[0]+f*dx,a[1]+f*dy),color,12,46)
for p,color in [(A,clay),(B,sea),(O,ink),(C,sea),(D,clay)]:
    dot(*p,20,color,paper,6)
label(800,831,'Start   (0, 0, 0)',48,align='middle',bold=True)
for x,y,s,c in [(548,741,'Y',sea),(515,452,'X',sea),(1052,741,'X',clay),(1070,369,'Y',clay)]:
    label(x,y,s,58,c,'middle',True)
label(1165,246,'X then Y',47,clay,bold=True)
label(1165,311,'(1, 1, 1)',55,clay,font=serif)
line(840,215,1121,215,clay,3)
label(92,280,'Y then X',47,sea,bold=True)
label(92,345,'(1, 1, 0)',55,sea,font=serif)
line(95,390,751,390,sea,3)
label(765,317,'Δz = 1',44,align='end',bold=True)
save('loop')
# R889/plane, R953/audit. Arrow lengths use the same scale on both sides.
header('Five local speeds, one long-wave limit', 'Independent walks in the plane give a shared effective speed around 0.8474. A correlated construction keeps a 4.70% directional speed gap.')
tag(85,228,'LOCAL SPEEDS',clay)
tag(903,228,'INDEPENDENT WALKS',sea)
line(800,200,800,685,rule,3)
for i,v in enumerate([.45,.65,.90,1.10,1.45]):
    y=304+87*i
    label(197,y+16,f'{v:.2f}',46,clay,'end',True)
    for x,s,c in [(250,v,clay),(923,.8474,sea)]:
        arrow((x,y),(x+310*s,y),c,12,33)
        dot(x,y,11,c)
line(1215,285,1215,674,sea,4)
label(1250,477,'≈ 0.8474',54,sea,bold=True)
label(1250,533,'all modes',42)
line(80,736,1520,736,rule,3)
label(80,825,'One correlated pattern leaves a',46)
label(755,825,'4.70%',48,clay,bold=True)
label(922,825,'directional speed gap.',46)
save('speed')
# R1073/direct/report.md and midpoint.log. Both estimators use .046.
header('Where you sample changes the error', 'RMS timing error as a percentage of peak predicted time shift. The same amplitude correction is used for both centers. M exceeds its second-half budget by 65.98 microtime units.')
label(80,221,'RMS timing error as a share of the peak predicted time shift',44)
dot(272,306,16,sea)
label(308,322,'Past-only center',41,sea,bold=True)
dot(1000,306,16,paper,clay,7)
label(1035,322,'Original center',41,clay,bold=True)
for i,(k,a,b) in enumerate([('W',1.101,.172),('M',1.214,.283),('P',1.212,.200)]):
    y=418+i*114
    label(80,y+19,k,56,bold=True)
    x=186+b*870; u=186+a*870
    line(x+233,y,u,y,rule,7)
    dot(x,y,17,sea); dot(u,y,16,paper,clay,7)
    label(x+38,y+16,f'{b:.3f}%',44,sea,bold=True)
    label(u+38,y+16,f'{a:.3f}%',44,clay,bold=True)
line(80,736,1520,736,rule,3)
label(80,825,'M exceeds its second-half limit by',45)
label(805,825,'65.98',49,clay,bold=True)
label(958,825,'millionths of a time unit.',45)
save('clock')
