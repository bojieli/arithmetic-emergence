from pathlib import Path
p=Path('jobs.py');s=p.read_text();s=s[:s.index(' grids=')]+''' grids=[(4,1,.0625),(8,1,.0625),(8,.5,.03125)]
 for rank in range(24):
  e,mode=[(0,0),(.15,0),(-.15,0),(.15,1)][rank//3%4]
  yield rank,(*grids[rank%3],e,mode,158,[50,60][rank//12])
'''+s[s.index('if __name__'):];p.write_text(s.replace('ae1295','ae1376'))
p=Path('combined.cu');s=p.read_text();r=Path('../../round1364/partition/equilibrium.cu').read_text()
s=s.replace('int main(',r[r.index('__constant__ double cs'):r.index('int main(')]+'int main(')
s=s[:s.index(' for(int i=1;i<=n;i++){')]+''' double s=1.25;int full=atoi(argv[7]);
'''+r[r.index(' double modes['):r.index('  for(int j=0;j<125;j++){',r.index('  if(full!=100)'))]+'''  double g=e*r*r/(sqrt(5.)*W*W);
  for(int j=0;j<125;j++){
   int t=i*w+j;
   auto &c=modes[3];
   x[t]=r*(-U+A0*c[0][j]+A1*c[2][j])+.006*G*dis[j];
   p[t]=r*(A0*f0*c[1][j]+A1*f1*c[3][j])+.006*G*vel[j];
   double b=mode?-A1:A1;
   x[t+125]=r*g*(A0*c[0][j]+b*c[2][j]);
   p[t+125]=r*g*(A0*f0*c[1][j]+b*f1*c[3][j]);
  }
 }
'''+s[s.index(' double *u,*z,*q;'):]
s=s.replace(' double k=1/(2-cbrt',r[r.index(' int blocks='):r.index(' double f=1/(2-cbrt')].replace('(n-1)*25','(n-1)*m*25').replace('partial(5*blocks)','partial(blocks)')+' double k=1/(2-cbrt')
s=s[:s.index('   double row[12]')]+'''   double row[29]={};bool all=t%lround(12/dt)==0;
   int end=all?n:lround(24/h)+1;
   charge<<<blocks,256>>>(u+w-125,z+w-125,sum,(n-1)*m+1,0);
   CK(cudaMemcpy(partial.data(),sum,partial.size()*sizeof(double),cudaMemcpyDeviceToHost));
   for(double val:partial)row[4]+=h*val/25;
   size_t count=(end+1)*w*sizeof(double);
   CK(cudaMemcpy(x.data(),u,count,cudaMemcpyDeviceToHost));
   CK(cudaMemcpy(p.data(),z,count,cudaMemcpyDeviceToHost));
   for(int loc=0;loc<3;loc++){
    int i=loc?lround(10/h):1;
    for(int a=0;a<m;a++){
     double factor=(loc==0?(a==0?1.:0.):loc==1?sqrt(4*a+1.):v[a])/(125*i*h);
     for(int j=0;j<125;j++)for(int b=0;b<4;b++){
      int ix=i*w+125*a+j;
      row[5+8*loc+b]+=factor*x[ix]*modes[3][b][j];
      row[9+8*loc+b]+=factor*p[ix]*modes[3][b][j];
     }
    }
   }
   {
    for(int i=1;i<end;i++){
'''+s[s.index('     double r=i*h,K=0,'):]
s=s.replace('row[4]+=K+J+U;row[5]+=H+I+U;row[6]+=f*(H+U)+(r<24?I:0);row[7]+=f*(K+U)+(r<24?J:0);','if(all){row[0]+=K+J+U;row[1]+=H+I+U;}row[2]+=f*(H+U)+(r<24?I:0);row[3]+=f*(K+U)+(r<24?J:0);').replace('j=4;j<8','j=0;j<4').replace('12,stdout)!=12','29,stdout)!=29')
p.write_text(s)
