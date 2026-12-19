from pathlib import Path
from xml.etree import ElementTree
import numpy as np
out=[]
put=out.append
def label(x,y,s,size=14,c='#213d51',a='middle'):
 put(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}" font-family="Helvetica,Arial,sans-serif">{s}</text>')
put('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 950 444"><rect width="950" height="444" fill="#f8fafc"/>')
label(38,35,'Predicted onset times align the early decay curves',24,a='start')
label(38,60,'Energy within radius 100, normalized to the early median and averaged over 100,000 time units',15,a='start')
cases=[('boost10_.05.txt',17.706302,'Tenfold boost','#a43843'),('boost_.05.txt',27.168486,'Equal-norm boost','#cf7c14'),('../../round657/leak/weak_1e-05_.05.txt',40.407428,'Seed 620','#14736e'),('../../round657/leak/weak_0_.05.txt',51.059862,'No added noise','#4246a1')]
for x0,start,end,xs,title in [(72,10,62,[10,20,30,40,50,60],'Simulation time (millions)'),(542,-2,10,[-2,0,2,4,6,8,10],'Time from predicted 1% loss (millions)')]:
 def X(t):return x0+362*(t-start)/(end-start)
 for y in [0,2,4,6,8,10,12]:
  yy=130+18*y
  put(f'<path d="M{x0} {yy}h362" stroke="#d5dfe7"/>')
  label(x0-8,yy+4,str(100-y)+'%',13,a='end')
 for t in xs:label(X(t),370,t,13)
 label(x0+181,396,title)
 if start<0:put(f'<path d="M{X(0)} 125v221" stroke="#668099" stroke-dasharray="4 4"/>')
 for i,(p,t,name,col) in enumerate(cases):
  a=np.loadtxt(p);x=a[19:,0]/1e6-(t if start<0 else 0)
  e=np.convolve(a[:,6]/np.median(a[1:5,6]),np.ones(20)/20,'valid')
  assert np.isfinite(e).all()
  pts=[f'{X(u):.2f},{130+1800*(1-v):.2f}' for u,v in zip(x,e) if start<=u<=end and v>.88]
  put(f'<polyline points="{" ".join(pts[::5])}" stroke="{col}" fill="none" stroke-width="2"/>')
  if start>0:
   z=70+214*i
   put(f'<path d="M{z} 93h25" stroke="{col}" stroke-width="3"/>')
   label(z+31,98,name,14,col,'start')
label(475,429,'Curves stop at the last available observation or 88% retention. No time shifts were fitted to these histories.',13)
put('</svg>')
Path('alignment.svg').write_text('\n'.join(out));ElementTree.parse('alignment.svg')
