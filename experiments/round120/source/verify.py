"""Check each compiled force against the scalar energy directional derivative."""
from pathlib import Path
import tempfile,subprocess,json
root=Path(__file__).resolve().parent
result=[]
for p,path in ((9,root),(25,root/'p25')):
    source=(path/'sim.cpp').read_text().split('int main()')[0]+'''
int main(){
  cout<<setprecision(17);
  Graph q(MODULUS,1,1);
  for(double e:{.125,.00390625}){
   q.eps=e;q.k=K0*e*e;q.l=1+K0-q.k;
   V x(q.N),z(q.N);
   for(int i=0;i<q.N;i++){
    x[i]=e*(cos(.211*i)+sin(.047*i)+.4);
    z[i]=e*(sin(.197*i)+.25);
   }
   auto energy=[&](double t){
    for(int i=0;i<q.N;i++)q.u[i]=x[i]+t*z[i];
    q.forces();
    long double out=0;
    for(int i=0;i<q.N;i++){
     for(int j=0;j<12;j++){
      double d=q.w[i]-q.w[q.adj[i][j]];
      out+=.5*(j<6?q.k:q.l)*q.b[i]*d*d;
     }
    }
    return out;
   };
   energy(0);long double g=0;
   for(int i=0;i<q.N;i++)g+=q.G[i]*z[i];
   cout<<e;
   for(double h:{.001,.0001,.00001}){
    auto a=energy(h),b=energy(-h);
    cout<<" "<<(a-b)/(2*h*g)-1;
   }
   cout<<"\\n";
  }
}
'''.replace('MODULUS',str(p))
    with tempfile.TemporaryDirectory() as d:
        exe=d+'/check'
        subprocess.run(['c++','-std=c++17','-O3','-x','c++','-','-o',exe],input=source,text=True,check=True)
        for line in subprocess.check_output([exe],text=True).splitlines():
            eps,*err=map(float,line.split())
            assert abs(err[-1])<1e-8
            result.append(dict(p=p,epsilon=eps,errors=err))
(root/'gradient.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
