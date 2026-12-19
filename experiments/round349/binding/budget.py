import gzip,json
from pathlib import Path
p,rows=json.load(gzip.open('../../round346/matter/long1.gz'))
E=rows[0][7]
lines=['time,action_inside_50,energy_inside_box,cumulative_export,total,closure_error']
for r in rows:
 total=r[7]+r[8]
 lines.append(','.join(map(str,(r[0],r[3],r[7],r[8],total,total-E))))
 assert abs(sum(r[11:15])-r[15]-r[7])<1e-12
Path('budget.csv').write_text('\n'.join(lines)+'\n')
last=rows[-1]
print('start / inside / export / final / difference / largest difference',E,last[7],last[8],sum(last[7:9]),sum(last[7:9])-E,max(abs(sum(x[7:9])-E)for x in rows))
print('relative closure',abs(sum(last[7:9])-E)/E,'action fractions',rows[0][3],last[3])
assert last[7]<0 and last[8]>E and abs(sum(last[7:9])-E)<2e-8
# Shared time axis and energy units for the two panels.
S=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="780" viewBox="0 0 1200 780" font-family="Arial" fill="#15344b"><rect width="1200" height="780" fill="#f3f8fa"/>']
def label(x,y,t,size=22,col='#15344b',weight=400,align='start'):
 S.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{align}">{t}</text>')
def line(x1,y1,x2,y2,color):
 S.append(f'<path d="M{x1},{y1}L{x2},{y2}" stroke="{color}" stroke-width="1.5"/>')
def plot(fn,top,lo,hi,steps,curves):
 X=lambda t:120+t/12800*835
 Y=lambda v:top+200*(hi-v)/(hi-lo)
 for h in steps:
  label(105,Y(h)+7,fn(h),20,align='end')
  line(120,Y(h),955,Y(h),'#8ba7b1' if h==0 else '#d2e1e5')
 for j,(f,title,col)in enumerate(curves):
  points=' '.join(f'{X(r[0]):.2f},{Y(f(r)):.3f}'for r in rows)
  S.append(f'<polyline points="{points}" stroke="{col}" fill="none" stroke-width="3" stroke-linejoin="round"/>')
  label(972,Y(f(rows[-1]))+6,title,20,col,700)
label(52,52,'A wave can become bound while energy is conserved',36,weight=700)
label(52,90,'Two spherical shells start with no attracting field. They generate one as they evolve.',24)
label(52,143,'Fraction of wave action inside radius 50',24,weight=700)
plot(lambda h:f'{round(100*h)}%',164,0,.7,[0,.2,.4,.6],[(lambda r:r[3],'42.6% at end','#006f69')])
label(52,415,'Energy in simulation units × 1,000',24,weight=700)
plot(lambda h:f'{h:g}',432,-2,4,[-2,0,2,4],[(lambda r:r[8]*1000,'Radiated','#a44a21'),(lambda r:1000*(r[7]+r[8]),'Sum','#15344b'),(lambda r:1000*r[7],'Inside box','#006f69')])
for x in range(0,12801,3200):label(120+x/12800*835,670,f'{x:,}',20,align='middle')
label(535,705,'Simulation time',21,align='middle')
label(52,751,'The energy curve counts radiation once it crosses the outer boundary at radius 4,800.',20)
Path('budget.svg').write_text(''.join(S)+'</svg>')
