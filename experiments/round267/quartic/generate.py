from pathlib import Path
p=Path('../../round247/resonance')
s=(p/'triad.cu').read_text()
s=s[:s.index('struct Run')]+'''struct Wave{int k,i,j;double a,b,c,d;};
struct Run{
   int id,n,N,d=3,on=1,blend=0;
   double gamma,K,H,f0,f1;
   Wave wave[7];
};
__global__ void init(Run r,double *x,double *p,int A,int B,int C){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.N)return;
   int v[4]={A,B,C,1};
   double X=0.,P=0.;
   for(int k=0;k<7;k++){
     Wave w=r.wave[k];
     double t=twopi*(((long long)i*w.k)%r.N)/r.N;
     double s,c;sincos(t,&s,&c);
     X+=v[w.i]*v[w.j]*(w.a*c-w.b*s);
     P+=v[w.i]*v[w.j]*(w.c*c-w.d*s);
   }
   x[i]=2*X;p[i]=2*P;
}
'''+s[s.index('__device__ double l('):]
s=s.replace('for(int sign:{1,-1})','for(int A:{1,-1,0})for(int B:{1,-1})for(int C:{1,-1})').replace('(r,x,p,sign)','(r,x,p,A,B,C)')
s=s.replace('j<=1024','j<=2048').replace('j==0||j==4||j==16||j==64||j==256||j==512||j==1024','j==0||(j>=4&&!(j&(j-1)))').replace('j==1024','j==2048')
s=s[:s.index('             printf(')]+'''             printf("%d %d %d %d %d %.20Lg %.17g\\n",r.id,A,B,C,j/4,total,values[G]);
'''+s[s.index('          }\n          if(j==2048'):]
s=s[:s.index('int main()')]+'''int main(){
  Run r;
  while(scanf("%d%d%d%lf",&r.id,&r.n,&r.N,&r.gamma)==4){
    for(auto &v:r.wave)if(scanf("%d%d%d%lf%lf%lf%lf",&v.k,&v.i,&v.j,&v.a,&v.b,&v.c,&v.d)!=7)exit(4);
    run(r);
  }
}
'''
Path('triad.cu').write_text(s)
s=Path('../../round264/cutoff/acquire.py').read_text().replace('r264','r267')
Path('acquire.py').write_text(s)
