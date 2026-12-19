from pathlib import Path
import os
final=Path.cwd()
os.chdir('../../round140/imprint')
x=Path('power.py').read_text()
exec(x[:x.rindex('exec(s.replace')])
s=s[:s.index('def job(j):')].replace('1.5*','3.0*')
exec(s)
s=s.replace("double A=.25*","double A=3.0*").replace(",D=.25*",",D=3.0*")
s=s[:s.index('  auto obs=')]+r'''
  int loc=lround(center);
  double enclosed=0,share=0;
  for(int j=-20*d;j<=20*d;j++){enclosed+=rho[loc+j];share+=norm(R[loc+j]);}
  cout<<setprecision(17)<<tick*dt<<" "<<peak<<" "<<Q<<" "<<dt*M/Q<<" "<<enclosed/Q<<" "<<share/W;
  for(int bits:{28,32,36,40,44,48,0}){
   double h=ldexp(e,bits);
   for(int j=loc-20*d;j<=loc+20*d;j++){
    Z amp{};
    for(int i=0;i<125;i++){
     double xx=u[j+range][i];if(bits)xx=nearbyint(xx*h)/h;
     amp+=xx*conj(psi[ii(i,mod(j-L/2))])*(10/norm2);
    }
    R[j]=amp;
   }
   for(int r:{1,2,4}){
    int m=5*d*r;Z v{};double den=0;
    for(int j=-m;j<m;j++){
      double z=pow(cos(tau*j/(4*m)),16)*norm(R[loc+j]);
      v+=polar(z,-delta*mod(j+loc-L/2));den+=z;
    }
    int ans=(3*int(round(arg(v*v)/delta))+10)%5;
    cout<<" "<<(den*dt>=1e-6?abs(v)/den:0)<<" "<<ans;
   }
  }
  cout<<endl;
 };
'''+s[s.index(' for(int n=0;n<=nt;'):]
def trial(j):
 r=[list(map(float,t.split()))for t in sp.check_output([exe,*map(str,j)],text=True).splitlines()]
 assert len(r)==341 and all(len(x)==48 for x in r)
 return j,r
jobs=[(8,1,a,b,1,1,g,120,.15,1)for g in [.001,0]for a,b in [(2,b)for b in range(-1,5)]+[(-1,2),(-1,-1)]]
assert 'A=3.0*' in s and 'D=3.0*' in s
with tempfile.TemporaryDirectory()as t:
 exe=t+'/test'
 sp.run(['c++','-O3','-std=c++17','-I../../round131/travel','-x','c++','-','-o',exe],input=s,text=True,check=True)
 with ThreadPoolExecutor(3)as pool:results=list(pool.map(trial,jobs))
(final/'data.json').write_text(json.dumps(results))
