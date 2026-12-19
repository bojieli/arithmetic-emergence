from pathlib import Path
s=Path('parent.cu').read_text()
s=s.replace('V=M*n*n,BS=256,NB=(V+BS-1)/BS,','BS=256,')
s=s.replace('static_assert(n%10==0&&M*1LL*n*n<2147483000LL);','''constexpr unsigned V=1u*M*n*n,NB=(V+BS-1)/BS;
constexpr int L=50,A=M*n,N=L*A,NS=N+18*A,NF=N+10*A;
static_assert(n%L==0&&M*1LL*n*n+BS<4294967296LL);''')
s=s.replace('int point(','unsigned point(').replace('return x+M*','return x+1u*M*')
s=s.replace('int neighbor(int i','unsigned neighbor(unsigned i').replace('i+M*n*','i+1u*M*n*')
s=s.replace('lap(const double*a,int i','lap(const double*a,unsigned i')
s=s.replace('int i=blockIdx','unsigned i=blockIdx')
s=s.replace('void filtered(const double*a,double*S){\n unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;\n S[i]', '''void filtered(const double*a,double*S,int start){
 int k=blockIdx.x*BS+threadIdx.x;if(k>=NS)return;
 unsigned i=k%A+1u*A*wrap(start+k/A-9);
 S[k]''')
s=s.replace('double*src,double f){\n unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;\n int x=i%M,y=i/M%n,w=i/M/n;\n double z=S[i]', '''double*src,double f,int start){
 int id=blockIdx.x*BS+threadIdx.x;if(id>=NF)return;
 int x=id%M,y=id/M%n,w=wrap(start+id/A-5);
 unsigned i=id%A+1u*A*w;
 double z=S[id+4*A]''')
s=s.replace('double2 q=u[i],p=v[i];','double2 q=u[i];')
s=s.replace('int l=neighbor(i,x,y,w,axis,j);','unsigned l=neighbor(i,x,y,w,axis,j);')
s=s.replace('double a=S[l];','double a=S[neighbor(id+4*A,x,y,id/A+4,axis,j)];')
# X neighbor must retain the local slab W index for S and src. Local indices include enough halo for wrap(w+h)=w+h.
s=s.replace('src[i]=gamma0','src[id]=gamma0').replace(' double a=2*q.x',' if(id<5*A||id>=N+5*A)return;\n double2 p=v[i];\n double a=2*q.x')
s=s.replace('const double*src,double f){\n unsigned i=blockIdx.x*BS+threadIdx.x;if(i>=V)return;','''const double*src,double f,int start){
 int id=blockIdx.x*BS+threadIdx.x;if(id>=N)return;
 unsigned i=id+1u*A*start;''')
s=s.replace('src[i]-lap(src,i,x,y,w)','src[id+5*A]-lap(src,id+5*A,x,y,id/A+5)')
s=s.replace('64ULL*V','48ULL*V+8ULL*(NS+NF)').replace('need>.94*avail','need>.95*avail||need+7000000000ULL>avail')
s=s.replace('&S,8ULL*V','&S,8ULL*NS').replace('&src,8ULL*V','&src,8ULL*NF')
s=s.replace('filtered<<<NB,BS>>>(a,S);matter<<<NB,BS>>>(S,u,v,src,f);neutral<<<NB,BS>>>(a,p,src,f);','''for(int start=0;start<n;start+=L){
   filtered<<<(NS+BS-1)/BS,BS>>>(a,S,start);
   matter<<<(NF+BS-1)/BS,BS>>>(S,u,v,src,f,start);
   neutral<<<(N+BS-1)/BS,BS>>>(a,p,src,f,start);
  }''')
Path('model.cu').write_text(s)
