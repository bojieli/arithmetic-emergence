from pair import *
dirs[1130]='mixture'
sets=[('First frequency, width 70',1123,1,'#176b82'),('First frequency, mixed widths',1130,1,'#774899'),('Second frequency, width 43.3',1124,2,'#0a8463'),('Second frequency, width 70',1128,2,'#b54620')]
ink='#152f42'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="930"><rect width="100%" height="100%" fill="#fffdf9"/>']
def label(x,y,s,size=21,color=ink,anchor='start',weight=400):
 svg.append(f'<text x="{x}" y="{y}" font-family="Helvetica,sans-serif" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')
def line(x,y,u,v,c='#d0dbe0',w=1.2):
 svg.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
def X(i):return 124+(i-2000)*.18
def Y(j,z):return (369-z*.31) if not j else (720-z*5.5)
label(60,57,'Can a long average hide a clock error?',44,weight=700)
label(60,103,'Four clocks move at 30% of the limiting speed. Each uses its own resting twin.',25)
label(60,148,'Error in elapsed time for successive intervals, in parts per million',26,weight=700)
for j,marks in enumerate([[400,200,0,-200,-400],[20,10,0,-10,-20]]):
 for z in marks:
  y=Y(j,z)
  line(124,y,1015,y,'#71828c' if not z else '#d0dbe0')
  label(108,y+7,str(z),20,anchor='end')
 for x in range(2000,7000,1000):
  label(X(x),536+j*323,str(x),19,anchor='middle')
label(60,578,'Detail for the three smaller errors',25,weight=700)
t=np.arange(8001)
L=1049
tau=t*np.sqrt(.91)
assert L*np.sqrt(.91)>=1000>(L-1)*np.sqrt(.91)
for k,(n,i,h,c) in enumerate(sets):
 r,w=traces(i,h)
 d=age(r,w)-tau
 v=(d[L:]-d[:-L])*1e6/tau[L]
 print(n,'whole',1e6*(d[-1]-d[2000])/(tau[-1]-tau[2000]),'rolling',min(v[2000:]),max(v[2000:]))
 x=141+(k%2)*445;y=184 if k<2 else 215
 line(x,y-7,x+35,y-7,c,5);label(x+47,y,n,20,c)
 for j in range(1 if k==3 else 2):
  pts=' '.join(f'{X(a):.2f},{Y(j,v[a]):.2f}' for a in range(2000,len(v),1))
  svg.append(f'<polyline points="{pts}" stroke="{c}" stroke-width="2.6" fill="none"/>')
label(550,910,'Start time of each 1,049-unit interval in the laboratory',23,anchor='middle')
Path('windows.svg').write_text(''.join(svg)+'</svg>')
