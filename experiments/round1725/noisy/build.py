from pathlib import Path
a=Path('../../round1706/observer/remote.py').read_text()
b=Path('../../round1724/population/remote.py').read_text()
s=a[:a.index('coeff=')]+b.splitlines()[0]+'''
run=int(Path.cwd().name[2:])
def clock(site,r,m,row,i):
  X,W=r[8:-8],-1j*velocity(r)/m
  T=np.arange(35945)*.5+1204
  h=10.
'''+b[b.index('  z=X+W'):b.index('  traces.append')].replace('if i==0:',"if site=='sensor':")+'''
  y=Y+(f*np.array(coeff[site,4])).sum(2)
  return y-y[0],bool(ok and np.diff(y,axis=0).min()>0),t
'''+a[a.index('def standing'):]
s=s.replace('return x,C,m,np.column_stack([z,y]),gap','return x,C,m,np.column_stack([z,y]),gap,np.column_stack([q,(r@(u+1j*w/np.linalg.norm(w)))/np.sqrt(250)])').replace('levels,C,m,y,gap=result','levels,C,m,y,gap,rproj=result')
s=s[:s.index('  ca,cok=')]+'''  ca,cok,tau=clock('sensor',q,mass,row,arm)
  obs,ook,_=clock('sensor',rproj,m,row,arm)
  T=np.arange(len(ca))*.5
  late=22792 if run==1676 else 27392
'''+s[s.index('  x.update(deviation='):].replace('22792:', 'late:')
Path('remote.py').write_text(s)
