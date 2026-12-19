from pathlib import Path
s=Path('parent.cpp').read_text().replace('N=15,S=N*N*N','N=5,S=N*N').replace('N*((y+N)%N+N*((w+N)%N))','N*((y+N)%N)')
s=s.replace('void run(int d,double amp,vector<double>&out){','void run(const char*tag,int d,double amp,bool nl,int time){')
s=s.replace(' q[0]=amp;',' q[0]=p[0]=amp;')
s=s.replace(' for(int t=0;t<4;t++){',' for(int t=0;t<5*d*time+2;t++){')
s=s.replace('gamma0*a','(nl?gamma0:0.)*a').replace('F[i]=gamma0*(f+E*pow(1-b[i]*b[i],1.5))-pow(s[i],5)/(d*d*d*d);','F[i]=nl?gamma0*(f+E*pow(1-b[i]*b[i],1.5))-pow(s[i],5)/(d*d*d*d):0.;')
s=s[:s.index('  for(int x:{1,2})')]+'''  if(abs(t+1-5*d*time)<=2)printf("%s %d %.9g %d %d %.17g\\n",tag,d,amp,int(nl),t+1-5*d*time,q[0]/amp);
 }
}
int main(int argc,char**argv){
 int time=atoi(argv[1]);
 for(int j=2;j<argc;j++){
  const char*tag=argv[j];init(tag);
  for(int d:{1,2,4,8,16,32,64}){
   run(tag,d,1.,false,time);
   for(double amp:{.001,.01,-.001,-.01})run(tag,d,amp,true,time);
  }
 }
}
'''
Path('response.cpp').write_text(s)
