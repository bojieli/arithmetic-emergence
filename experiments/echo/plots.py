import csv,math,subprocess
from pathlib import Path
with open('traces.csv') as f:
    a=csv.reader(f);next(a);data=list(zip(*[list(map(float,row)) for row in a]))
def plot(file,tracks,start,end,step,ylim):
    w,h=1060,90+152*len(tracks)
    svg=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="100%" height="100%" fill="#f5f7f6"/>']
    def label(x,y,s,sz=21,col='#233947',a='start'):
        svg.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{sz}" fill="{col}" text-anchor="{a}">{s}</text>')
    def line(x,y,u,v,col='#c5d4d3'):
        svg.append(f'<path d="M{x},{y} L{u},{v}" stroke="{col}" fill="none"/>')
    X=lambda t:185+830*(t-start)/(end-start)
    for i in range(round((end-start)/step)+1):
        t=start+i*step
        line(X(t),18,X(t),h-82)
        label(X(t),h-50,f'{t:.3f}'.rstrip('0').rstrip('.'),19,a='middle')
    for i,(col,name,ink) in enumerate(tracks):
        y=87+152*i
        line(185,y,1015,y,'#7e9497')
        label(14,y-7,name,22,ink)
        label(14,y+23,'± '+str(ylim),18)
        pts=' '.join(f'{X(t):.2f},{y-64*z/ylim:.2f}' for t,z in zip(data[0],data[col]) if start-1e-10<=t<=end+1e-10)
        svg.append(f'<polyline points="{pts}" stroke="{ink}" stroke-width="2.8" fill="none" stroke-linejoin="round"/>')
    label(600,h-15,'Time in periods of the original field',20,a='middle')
    Path(file+'.svg').write_text(''.join(svg)+'</svg>')
    subprocess.run(['rsvg-convert','-f','pdf','-o',file+'.pdf',file+'.svg'],check=True)
plot('early',[(3,'Poincaré','#006c67'),(4,'Prism','#a44223'),(2,'Projective','#344c82')],.02,.23,.03,.035)
plot('hidden',[(3,'Electric','#006c67'),(7,'Magnetic × c','#a44223')],.49,.51,.005,.055)
