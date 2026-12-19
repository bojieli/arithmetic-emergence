from pathlib import Path
s=Path('../../round1218/central/central.cpp').read_text()
m=Path('../../round1221/memory/memory.cpp').read_text()
def part(t,a,b):
 i=t.index(a)
 return t[i:t.index(b,i)]
s=s.replace('768/h','1280/h').replace('(T+88)','(atof(argv[11])==1?352.:256.)')
s=s.replace('   u[a0]=F*',part(m,'   double r=atof(argv[11])','   u[a0]=(r-1)*Z')+'   u[a0]=(r-1)*Z+F*').replace('   p[a0]=F*','   p[a0]=sqrt(B)*(r-1)*V/32+F*')
s=s.replace(' auto eval=',part(m,' double xe=0;',' auto eval=')+' auto eval=')
s=s.replace('   double xe=ME/E;',part(m,'   double xm=0','   double xq=').replace('j<5','j<25').replace('i+j*n','25*i+j').replace('ip+j*n','25*ip+j').replace('(i+n-1)%n+j*n','25*((i+n-1)%n)+j').replace('/5;','/25;').replace('(5*h)','(25*h)').replace('2.5*mp','12.5*mp').replace('1.25*B','6.25*B'))
s=s.replace('printf(" %.16g %.16g\\n",avg,','printf(" %.16g %.16g %.16g %.16g %.16g %.16g %.16g\\n",1+avg,rho(t,xe),xm/den,loc/den,den*h/25,vel(t,xe),')
s=s.replace('  for(int r=0;r<3;r++){',part(m,'  double k1=vel','  for(int r=0;r<3;r++){')+'  for(int r=0;r<3;r++){')
s=s.replace(' auto eval=', ''' int ys[25],yr[25];
 for(int j=0;j<25;j++){
  ys[j]=atoi(argv[13])?j/5*5+(j+1)%5:ny[j];
  yr[j]=atoi(argv[13])?j/5*5+(j+4)%5:py[j];
 }
 auto eval=''')
u=s.index(' auto eval=')
s=s[:u]+s[u:].replace('ny[j]','ys[j]').replace('py[j]','yr[j]')
Path('combined.cpp').write_text(s.replace('r0[j]', '::r0[j]'))
t=Path('../../round1221/memory/run.py').read_text().replace("for a in [1,.0625]:","for a in [.0625,1]:").replace('for sine in range(1+(r!=1))','for sine in range(1+int(h==.25))').replace('ratio(r,sine),sine','r,0,sine').replace("'./memory'","'./combined'").replace('),20)', '),21)').replace('ThreadPoolExecutor(3)','ThreadPoolExecutor(2)')
t=t[:t.index('def ratio(')]+t[t.index('def name('):]
Path('run.py').write_text(t.replace('sine','abelian'))
