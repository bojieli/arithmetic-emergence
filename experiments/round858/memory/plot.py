from analyze import *
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="685" viewBox="0 0 1080 685"><rect width="100%" height="100%" fill="#fafbf8"/><g font-family="Helvetica,Arial,sans-serif" fill="#24344a">']
def text(x,y,msg,size=16,anchor='start',color='#24344a'):
 s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}">{msg}</text>')
def line(x,y,u,v,c='#dae0e7',w=1):
 s.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
text(35,41,'After a finite pulse, the receiver clocks keep oscillating',28)
text(35,69,'Radial curvature response to a neutral pulse ending at t = 450   •   Time step 0.0625   •   Spatial step 2',16)
z=load('fold_*_2.0_0.0625_8640_10000_145')
C=['#027768','#ba4927','#6056aa']
for i,k in enumerate(['W   weak','M   mixed','P   pure']):
 x=620+i*142;line(x,105,x+23,105,C[i],3);text(x+30,110,k)
def X(t):return 90+950*(t-540)/8100
for k,(y0,low,hi,ticks,title) in enumerate([(140,-4,20,range(-4,21,4),'Age shift after removing common delay  (×1000 microtime)'),(402,-48,48,range(-40,41,20),'Mean rate in each 180-unit interval  (ppm)')]):
 text(35,y0-23,title,18)
 Y=lambda x:y0+207*(hi-x)/(hi-low)
 for j in ticks:
  line(90,Y(j),1040,Y(j),'#8795a4' if not j else '#dfe5ec')
  text(76,Y(j)+5,j,14,'end')
 for t in [540,1440,2880,4320,5760,7200,8640]:
  line(X(t),y0,X(t),y0+207)
  if k:text(X(t),636,t,14,'middle')
 for i in [2,1,0]:
  r=z[i]['R']
  if k:
   t=np.arange(540,8640,180)
   pts=[(X(a+90),Y(slope(r[a:a+181],np.arange(181)))) for a in t]
  else:
   rr=savgol_filter(r,65,2)
   pts=[(X(t),Y(rr[t]/1000)) for t in range(540,8641,7)]
  assert all(y0-4<=y<=y0+211 for x,y in pts)
  s.append(f'<polyline stroke="{C[i]}" fill="none" stroke-width="2.25" points="'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'"/>')
text(566,665,'Simulation time',15,'middle')
s.append('</g></svg>')
Path('memory.svg').write_text('\n'.join(s))
