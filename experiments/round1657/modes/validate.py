import re,numpy as np
from pathlib import Path
a=np.zeros((125,125));j=np.arange(125)
for k in ['nx','px','ny','py']:
 v=np.fromstring(re.search(k+r'\[125\]=\{([^}]+)',Path('graph.h').read_text())[1],sep=',').astype(int)
 a[j,v]=1
L=(4*np.eye(125)-a)/8
x=j//5%5;y=j//25
for u,m in [(np.sqrt(2)*np.cos(2*np.pi*y/5),(2-2*np.cos(2*np.pi/5))/8),(np.sqrt(2)*np.cos(4*np.pi*(x+y)/5),(4-4*np.cos(4*np.pi/5))/8)]:
 assert abs(L@u-m*u).max()<1e-12 and abs(u@u-125)<1e-10 and abs(u.reshape(5,25).sum(0)).max()<1e-12
 print(m,abs(L@u-m*u).max())
