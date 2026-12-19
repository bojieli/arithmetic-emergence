"""Differentiate a forward-edge energy against the actual reciprocal simulation force."""
from run import *
s=(root/'check.cpp').read_text()
a=s.index('  double j0=0;')
b=s.index('   avg(x,m);')
d=s.index('    prev[i]=2*x[i]')
s=s[:a]+'''
  V direction(N),seed(N);
  for(int i=0;i<N;i++){
   seed[i]=eps*(.12+.23*cos(.0381*i)+.42*sin(.814*i));
   direction[i]=eps*(.2+.33*sin(.017*i)+.35*cos(.293*i));
  }
  auto energy=[&](double step){
   for(int i=0;i<N;i++)x[i]=seed[i]+step*direction[i];
   avg(x,m);
   long double pot=0;
   for(int i=0;i<N;i++){
    double v0=L(m,i)/C,S=m[i]-v0;
    b[i]=S/hypot(eps,S); v[i]=x[i]-v0;
    if(full)pot+=pow(S,6)/6;
   }
   for(int i=0;i<N;i++)for(int group:{0,12})for(int j=group;j<group+3;j++){
    int q=adj[i][j]; double c=group==0?.8*k:.2*k;
    pot-=.0005*c*(b[i]+b[q])*pow(v[i]-v[q],2);
   }
   return pot;
  };
  x=seed; double src=0,rest=0,e[]={1};int t=0;
  long double dot=0;
'''+s[b:d]+'''
    dot-=a*direction[i];
   }
   cout<<id<<" "<<dot;
   for(double step:{1e-3,1e-4,1e-5}){
    long double p=energy(step),m=energy(-step);
    cout<<" "<<(p-m)/(2*step*dot)-1;
   }
   cout<<"\\n";
 }
}
'''
s=s.replace('while(cin','int full;while(cin').replace('>>T>>amp','>>T>>full>>amp').replace('qt[i]=S*S*S*S*S','qt[i]=full*S*S*S*S*S')
cases=[(p,n,z) for p in (5,25) for n in (1,8,128) for z in (0,1)]
data=''.join(' '.join(map(str,[i,p,1,n,10,1,1,1,z,0,1,0,*([1]*(2*p))]))+'\n' for i,(p,n,z) in enumerate(cases))
with tempfile.TemporaryDirectory() as d:
    exe=d+'/test'
    subprocess.run(['c++','-std=c++17','-O3','-x','c++','-','-o',exe],input=s,text=True,check=True)
    out=subprocess.check_output([exe],input=data,text=True)
rows=[]
for t in out.splitlines():
    i,v,*err=map(float,t.split())
    rows.append(dict(case=cases[int(i)],derivative=v,relative_errors=err))
(root/'grad.json').write_text(json.dumps(rows,indent=2)+'\n')
print(out)
