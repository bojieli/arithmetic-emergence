from pathlib import Path
s=Path('../../round61/twopass/twopass.cu').read_text()
def sub(a,b,n=1):
 global s
 assert s.count(a)==n,a
 s=s.replace(a,b)
sub('int main(int argc,char**argv){',r'''
__global__ void predict(Graph graph,const double*u,double*p,double *forecast,int N){
 int i=blockIdx.x*256+threadIdx.x;if(i>=N)return;
 double e;double q=2*u[i]-p[i]+graph.dt*graph.dt*graph.rhs(i,u,e); p[i]=q;forecast[i]=q;
}
__global__ void respond(const double*f,double*u,double*p,unsigned char*left,int L,int rule,unsigned *events){
 int k=blockIdx.x*256+threadIdx.x;if(k>=L)return;
 if(rule==3&&left[k]){left[k]--;return;}
 double d[5];double sum=0;
 for(int j=0;j<5;j++){int i=5*k+j;d[j]=u[i]-f[i];sum+=d[j];}
 double mean=(rule==1||rule==4)?.2*sum:0.;
 double e=0;
 for(int j=0;j<5;j++){double x=d[j]-mean;e+=x*x;}
 if(.2*e<=1e-9)return;
 if(rule==3)left[k]=3;
 double a=0,b=0;
 for(int j=0;j<5;j++){a+=f[5*k+j];b+=p[5*k+j];}
 for(int j=0;j<5;j++){u[5*k+j]=.2*a+(rule==4?0.:d[j]);p[5*k+j]=.2*b;}
 atomicAdd(events,1U);
}
int main(int argc,char**argv){''')
sub('int quick=atoi(argv[1]),axis=0','int rule=atoi(argv[1]),axis=0')
sub('double dt=.2,v=.35','double dt=.2,v=atoi(argv[2])==27?.27:.35')
sub('int times[]={212,394,424,454};','int times[]={212,394,424,454,514};')
sub('t<=454','t<=514',2)
sub('pos<=4','pos<=5')
sub('4ULL*size2','5ULL*size2')
sub('host(4*size2)','host(5*size2)')
sub('4ULL*L*sizeof(double4)','5ULL*L*sizeof(double4)')
sub('&gpu,4*sizeof(Totals)','&gpu,5*sizeof(Totals)')
start=s.index(' for(int blank=0;');end=s.index('  for(int phase=0;',start)
s=s[:start]+''' double*forecast;unsigned char*left;unsigned *events;
 CHECK(cudaMalloc(&forecast,8ULL*N));CHECK(cudaMalloc(&left,L));CHECK(cudaMalloc(&events,515*5*sizeof(unsigned)));
 for(int blank=0;blank<2;blank++)for(int a=1;a<5;a++)for(int mode=0;mode<5;mode++){
  if(!rule&&mode!=0)continue;
  if(mode==4&&a!=1)continue;
  bool old=mode==0||mode==1||mode==2,newwrite=mode==0||mode==1||mode==3;
  int b2=mode==1?2:4,a2=a;
  CHECK(cudaMemset(events,0,515*5*sizeof(unsigned)));
'''+s[end:]
sub('   pos=0;','''   CHECK(cudaMemset(left,0,L));CHECK(cudaMemcpy(forecast,u,8ULL*N,cudaMemcpyDeviceToDevice));
   pos=0;''')
sub('mode==6&&t==214?-.01:.01','.01')
sub('    if(t<454){update<<<(N+255)/256,256>>>(g,u,p,N);swap(u,p);}', '''    if(rule)respond<<<nb,256>>>(forecast,u,p,left,L,rule,events+515*phase+t);
    if(t<514){predict<<<(N+255)/256,256>>>(g,u,p,forecast,N);swap(u,p);}''')
sub('for(int k=0;k<4;k++)','for(int k=0;k<5;k++)',3)
sub('host.data(),dev,4*size2','host.data(),dev,5*size2')
sub('Totals sums[4];','unsigned hist[5][515];CHECK(cudaMemcpy(hist,events,sizeof(hist),cudaMemcpyDeviceToHost));Totals sums[5];')
sub('   puts("");if(fwrite','''   for(auto &v:hist){
    unsigned long long silent=0;
    for(int i=0;i<=514;i++)if(i!=0&&i!=2&&i!=212&&i!=214)silent+=v[i];
    printf(" %u %u %u %u %llu",v[0],v[2],v[212],v[214],silent);
   }
   puts("");if(fwrite''')
Path('autonomous.cu').write_text(s)
