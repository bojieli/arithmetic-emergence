from pathlib import Path
s=Path('../../round67/autonomous/autonomous.cu').read_text()
def sub(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
i=s.index(' if(rule==3&&left');j=s.index('int main(',i)
s=s[:i]+r''' double d[5],sum=0,a=0,b=0;
 for(int j=0;j<5;j++){
  int i=5*k+j;
  double g=f[i];
  if(rule==1)g=double(float(g));
  if(rule>=2&&rule<=4){
    double scale=double(1<<(17-rule));
    g=nearbyint(g*scale)/scale;
  }
  if(rule==7||rule==8)g+=(j<2?1.:-1.)/double(1<<(22-rule));
  d[j]=u[i]-g;sum+=d[j];a+=g;b+=p[i];
 }
 double e=0;
 for(int j=0;j<5;j++){double x=d[j]-.2*sum;e+=x*x;}
 bool active=.2*e>1e-9;
 left[k]=active;
 unsigned mask=__ballot_sync(__activemask(),active);
 if((threadIdx.x%32)==0&&mask)atomicAdd(events,unsigned(__popc(mask)));
 if(!active)return;
 for(int j=0;j<5;j++){u[5*k+j]=.2*a+d[j];p[5*k+j]=.2*b;}
}
__global__ void audit_sites(Graph g,const unsigned char*left,Center ctr,unsigned*inside){
 int i=blockIdx.x*256+threadIdx.x;
 if(i>=g.m*g.h*g.n)return;
 double x=.2*remainder(i%g.m-ctr.x,double(g.m)),y=.2*remainder(double(i/g.m%g.h),double(g.h)),w=.2*remainder(i/g.m/g.h-ctr.w,double(g.n));
 bool ok=left[i]&&x*x+y*y+w*w<=100+1e-9;
 unsigned mask=__ballot_sync(__activemask(),ok);
 if((threadIdx.x%32)==0&&mask)atomicAdd(inside,unsigned(__popc(mask)));
}
'''+s[j:]
sub('v=atoi(argv[2])==27?.27:.35','v=.35')
sub('  if(!rule&&mode!=0)continue;', '''  if(mode==1||(!rule&&a!=1)||(rule>=7&&mode!=4))continue;''')
sub('515*5*sizeof(unsigned)));\n for(int blank','517*5*sizeof(unsigned)));\n for(int blank')
sub('cudaMemset(events,0,515*5','cudaMemset(events,0,517*5')
sub('phase,t,R,.01);','phase,t,R,(rule==5||rule==6)&&t==0?.005:.01);')
sub('phase,t-212,R,.01);','phase,t-212,R,(rule==5||rule==6)&&t==212?.005:.01);')
sub('    if(rule)respond<<<nb,256>>>(forecast,u,p,left,L,rule,events+515*phase+t);','''    if(rule!=6)respond<<<nb,256>>>(forecast,u,p,left,L,rule,events+517*phase+t);
    if(t==0||t==212)audit_sites<<<nb,256>>>(g,left,cen[t==212],events+517*phase+515+(t==212));''')
sub('unsigned hist[5][515]','unsigned hist[5][517]')
sub('printf(" %u %u %u %u %llu",v[0],v[2],v[212],v[214],silent);','printf(" %u %u %u %u %llu %u %u",v[0],v[2],v[212],v[214],silent,v[515],v[516]);')
Path('precision.cu').write_text(s)
