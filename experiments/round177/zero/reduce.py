from pathlib import Path
import json,struct,math,statistics
def prediction(rows):
 q,w,x,y,j,k,g,e=zip(*rows)
 dv=[(b-a*i/z)/z for a,b,i,z in zip(j,k,w,q)]
 dx=[(b-a*i/z)/z for a,b,i,z in zip(x,y,w,q)]
 return dict(endpoint=e[-2]/q[-2]-e[0]/q[0],dv=dv[-2]-dv[0],dx=.5*(dx[-1]+dx[-2]-dx[1]-dx[0]),
  gradient=statistics.mean(a/b for a,b in zip(g[:-2],q[:-2])),
  drift=max(abs(a/q[0]-1) for a in q),leak=max(abs(a/q[0]) for a in w),
  continuity=max(abs(5*(b-a)-c) for a,b,c in zip(dx,dx[1:],dv)),Q=q[0]/4)
