from pathlib import Path
base=Path('../../round1649/long')
for f in ['jobs.py','launch.py','fetch.py','coupling.cu','analyze.py','score.py']:
 s=(base/f).read_text().replace('ae1649','ae1664').replace('ae1647','ae1657')
 if f=='coupling.cu':
  s=s[:s.index('   double eps=0;')]+'''   x[z]+=.01*G*dis[0][j];p[z]+=.01*G*vel[0][j];
   double co[]={1.,0.,sqrt(.5),sqrt(.5)},si[]={0.,1.,sqrt(.5),-sqrt(.5)};
   for(int c=0;c<4;c++){
    double axis=co[c]*r0[j%25]+si[c]*i0[j%25];
    x[z+(c+1)*L]=r*(-U+A0*axis+A1*r1[j%25])+.01*G*dis[0][j];
    p[z+(c+1)*L]=r*(A0*f0*axis+A1*f1*i1[j%25])+.01*G*vel[0][j];
   }
'''+s[s.index('  }\n }\n double *a,*v;'):]
 if f in ('analyze.py','score.py'):
  s=s.replace('[0.,.01,.02,.04,.08]','[0,1,2,3,4]').replace("['eps']","['arm']")
 if f=='analyze.py':
  s=s.replace('../ae1642','../ae1649').replace('shape=(19201','shape=(38401').replace(' rows=[]',''' assert abs(a[:,0,5:]-b[:,1,5:]).max()<1e-10
 assert np.ptp(a[0,:,4])<1e-10
 for j in (5,9):assert np.ptp(np.linalg.norm(a[0,:,j:j+2],axis=1))<1e-12
 rows=[]''').replace('prefix=float(abs(u[:19201,5:]-b[:,i,5:]).max()),eps=lam','launch=float(u[0,0]/a[0,0,0]-1),arm=lam')
 if f=='score.py':
  s=s.replace('joint=valid and violation','joint=valid and r["far"]')
 Path(f).write_text(s)
