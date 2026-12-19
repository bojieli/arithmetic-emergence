from pathlib import Path
p=Path('../../round247/resonance')
s=(p/'triad.cu').read_text()
s=s[:s.index('struct Run')]+'''struct Run{
   int id,n,N,blend,P,I[3],d=3,on=1;
   double gamma,phi,A[3],z[6],K,H,f0,f1;
};
__global__ void init(Run r,double *x,double *p,double sign){
   int i=threadIdx.x+blockIdx.x*blockDim.x;
   if(i>=r.N)return;
   double u=0,v=0;
   for(int j=0;j<3;j++){
     double t=twopi*(((long long)i*r.I[j])%r.N)/r.N+(j==2?r.phi:0.);
     double s,c;sincos(t,&s,&c);
     u+=r.A[j]*c;v+=r.A[j]*(r.z[2*j]*c-r.z[2*j+1]*s);
   }
   x[i]=2*sign*u;p[i]=2*sign*v;
}
'''+s[s.index('__device__ double l('):]
s=s.replace('if(i==0) E[gridDim.x]=value;', '''if(i==0) E[gridDim.x]=value;
    for(int j=0;j<3;j++){
       int t=abs(r.I[j]);
       if(i==t)E[gridDim.x+1+2*j]=value;
       if(i==r.N-t)E[gridDim.x+2+2*j]=value;
    }''').replace('G+1','G+7').replace('j<=1024','j<=4*r.P').replace('j==1024','j==4*r.P')
s=s.replace('j==0||j==4||j==16||j==64||j==256||j==512||j==4*r.P','j==0||(j>=4&&!(j&(j-1)))')
s=s[:s.index('             printf(')]+'''             printf("%d %d %d %.20Lg %.17g %.17g %.17g %.17g\\n",r.id,sign,j/4,total,values[G],
                     values[G+1]+values[G+2],values[G+3]+values[G+4],values[G+5]+values[G+6]);
'''+s[s.index('          }\n          if(j==4*r.P'):]
s=s[:s.index('int main()')]+'''int main(){
  Run r;
  while(scanf("%d%d%d%d%d%lf%lf",&r.id,&r.n,&r.N,&r.blend,&r.P,&r.gamma,&r.phi)==7){
    for(auto &v:r.I)if(scanf("%d",&v)!=1)exit(4);
    for(auto &v:r.A)if(scanf("%lf",&v)!=1)exit(4);
    for(auto &v:r.z)if(scanf("%lf",&v)!=1)exit(4);
    run(r);
  }
}
'''
Path('triad.cu').write_text(s)
s=(p/'acquire.py').read_text().replace('r247','r264')
s=s[:s.index('def line(')]+'''if __name__=='__main__':
    if '--build' in sys.argv:subprocess.run(cmd(),input='',text=True,check=True)
    else:
        with open('raw.txt','x') as dest:
            subprocess.run(cmd(),input=Path('inputs.txt').read_text(),text=True,stdout=dest,check=True)
'''
Path('acquire.py').write_text(s)
