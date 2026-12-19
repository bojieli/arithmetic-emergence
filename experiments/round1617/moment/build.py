from pathlib import Path
src=Path('../../round1607/history')
def get(n):return (src/n).read_text()
def save(n,s):Path(n).write_text(s)
for f in ['launch.py','fetch.py']:save(f,get(f).replace('ae1607','ae1617'))
save('jobs.py',get('jobs.py').replace('ae1596','ae1614').replace('288,1,4201','576,1,4301'))
s=get('coupling.cu')
s=s[:s.index('   double u=(r/sqrt(B)-1800.')]+'''   double u=(r/sqrt(B)-2000.)/576.,w=max(0.,1.-u*u);
   double P=576.*pow(w,6)/D,V=-12*u*pow(w,5)/D;
   double N=.47915742374995507;
   double Q=N*(1-15*u*u)*P,R=N*((1-15*u*u)*V-30*u*pow(w,6)/D);
   double early[]={0.,.02,-.02,0.,0.},late[]={0.,0.,0.,.02,-.02};
'''+s[s.index('   double base='):]
save('coupling.cu',s)
s=get('analyze.py').replace('width,center):','width,center,null=False):').replace('leggauss(8)','leggauss(10)').replace('((1-u*u)**6@w)','(((1-u*u)**6*(.47915742374995507*(1-15*u*u) if null else 1))@w)')
s=s[:s.index(' A=weight*dst')]+''' P=width*w**6/D
 V=-12*u*w**5/D
 if null:
  V=.47915742374995507*((1-15*u*u)*V-30*u*w**6/D)
  P=.47915742374995507*(1-15*u*u)*P
 A=weight*dst(c*P/2,type=1,norm='ortho')/omega
 B=weight*dst(c*V/2,type=1,norm='ortho')/omega**2
'''+s[s.index(' def exact(t)'):]
s=s[:s.index(' A=lattice(h,288')]+''' A=lattice(h,576,2000);B0=lattice(h,576,2000,True)
 C=incident(t+1204,10.,576,2000);D=incident(t+1204,10.,576,2000,True)
 for i,(early,late) in enumerate([(0,0),(.02,0),(-.02,0),(0,.02),(0,-.02)]):
'''+s[s.index('  lam=1.;e=.006'):]
s=s.replace('x=dict(seed=seed','x=dict(launch=float(a[0,i,0]),seed=seed').replace("paths[noise,i]=pred","paths[noise,i]=pred-tau[:-32,None]\n     x['absolute']=float(abs(paths[noise,i]).max())")
s=s[:s.index('  if all((noise,i)')]+'''  if all((noise,i) in paths for i in range(5)):
   z,p,m,q,n=[paths[noise,i][2792:] for i in range(5)]
   row=next(x for x in rows if x['arm']==0 and x['noise']==noise)
   for parity,u,v in [('odd',(p-m)/2,(q-n)/2),('even',(p+m)/2-z,(q+n)/2-z)]:
    def stats(y):return [float(np.sqrt(np.mean(y*y))),float(abs(y).max()),*y[-1].tolist()]
    row[parity]=dict(F=stats(u),G=stats(v),ratio=float(np.linalg.norm(v)/np.linalg.norm(u)),projection=float(np.sum(u*v)/np.sum(u*u)))
'''+s[s.index(' return hashlib.sha256(a)'):]
save('analyze.py',s)
s=get('score.py').split('  for a in groups:')[0]+'''  print('absolute passes F G',*[sum(all(r['valid'] and r['absolute']<=.05 for r in a if r['arm'] in arms) for a in groups) for arms in [(0,1,2),(0,3,4)]])
  print('odd below quarter',sum('odd' in a[0] and a[0]['odd']['ratio']<.25 for a in groups))
  for a in groups:
   f,g=[(a[j]['launch']+a[j+1]['launch'])/2-a[0]['launch'] for j in [1,3]]
   print(a[0]['seed'],'energy ratio',g/f,'odd even',a[0].get('odd'),a[0].get('even'))
'''
save('score.py',s)
