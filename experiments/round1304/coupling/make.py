from pathlib import Path
def edit(f,*pairs):
 p=Path(f);s=p.read_text()
 for a,b in pairs:
  assert a in s
  s=s.replace(a,b)
 p.write_text(s)
for n in ['fetch.py','launch.py']:edit(n,('1301','1304'))
edit('launch.py',("'estimator.py',",""),("equilibrium.cu","coupling.cu"))
edit('start.sh',('equilibrium','coupling'))
edit('monitor.py',('>=288','>=144'))
edit('jobs.py',('ae1298','ae1301'),('equilibrium','coupling'),('for s in [1.25,1.125,1,1.5]:yield rank,(s,h,d,0,1,rank+65)','for profile in [0,1]:yield rank,(1.25,h,d,profile,int(rank!=19),rank+65)'))
s=Path('equilibrium.cu').read_text()
s=s[:s.index(' int i=',s.index('void kick'))]+''' __shared__ double t[128],z[128];
 int j=threadIdx.x,i=blockIdx.x+1,k=i*125+blockIdx.y*L;
 double lam=.25*blockIdx.y,r=h*i,u=j<125?x[k+j]:0.;
 t[j]=u;__syncthreads();
 for(int m=64;m;m/=2){if(j<m)t[j]+=t[j+m];__syncthreads();}
 double mean=t[0]/125,rho=1+mean/r,y=u-mean;
 z[j]=y*(rho+.5*lam*y/r);
 __syncthreads();
 double f=j<125?(z[nx[j]]+z[px[j]]+z[ny[j]]+z[py[j]]-4*z[j])/8:0.;
 t[j]=y*f/r;__syncthreads();
 for(int m=64;m;m/=2){if(j<m)t[j]+=t[j+m];__syncthreads();}
 if(j<125){
  double acc=B*(x[k+j-125]+x[k+j+125]-2*u)/(h*h);
  p[k+j]+=d*(acc+(rho+lam*y/r)*f+(1-lam)*t[0]/125);
 }
}
'''+s[s.index('__constant__ double cs'):]
s=s.replace('kick<<<grid,128>>>','kick<<<dim3(n-1,5),128>>>')
s=s.replace('   for(int c=0;c<4;c++){\n    double eps=c==0?.001:c==1?.003:c==2?.006:.01;', '''   if(!ell){
    double phi=-.5*(m0*m0+m1*m1)*A*A*sqrt(M_PI)*W*W*W*erf(r/W)/(4*B*r);
    x[z]=r*phi+G*(r0[j%25]+r1[j%25]);p[z]=G*(m0*i0[j%25]+m1*i1[j%25]);
   }
   double eps=full?.01:0;
   x[z]+=eps*G*dis[0][j];p[z]+=eps*G*vel[0][j];
   for(int c=0;c<4;c++){
    eps=0;''')
s=s.replace('     for(int j=0;j<125;j++){\n      int k=offset', '''     double mean=0;
     for(int j=0;j<125;j++)mean+=x[offset+125*i+j]/125;
     for(int j=0;j<125;j++){
      int k=offset''').replace('z[j]=x[k]*(2+x[k]/r);','double y=x[k]-mean;z[j]=y*(2*(1+mean/r)+.25*b*y/r);')
s=s[:s.index('    double row[388]')]+'''    double row[13]={whole?E*h/125:0,whole?Q*h/125:0,I*h/125,C*h/125,Jz*h/25};
    for(int j=0;j<8;j++)row[5+j]=proj[j];
    if(fwrite(row,sizeof(double),13,stdout)!=13)return 3;
'''+s[s.index('   }\n  }\n  if(t==lround(T/dt))break;'):]
Path('coupling.cu').write_text(s)
