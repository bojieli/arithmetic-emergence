from pathlib import Path
import subprocess,tempfile,json,random,math
from formula import confound
original=[(12,2,1),(12,3,1),(12,4,1),(12,6,1),(12,6,2),(12,12,1),(12,12,2),(14,7,1),(14,14,7),(18,9,3),(18,9,2)]
def jobs():
 rng=random.Random(21903498)
 rows=[]
 for L,m,q in original:
  for mode,gamma in [('fixed',.032),('zero',0),('random',rng.uniform(.01,.06))]:
   for h in [.01,.1,1,4]:rows.append((mode,L,m,q,h,gamma,1))
  rows.extend([('linear',L,m,q,4,0,0),('none',L,m,q,0,.032,1)])
 for m in range(1,17):
  q=m//math.gcd(m,12)
  gamma=rng.uniform(.01,.06)
  for h in [.01,.1,1,4]:rows.append(('extra',12,m,q,h,gamma,1))
 rows.extend([('matched',*r,1)for r in confound()])
 rng.shuffle(rows);return rows
def code(L):
 s=Path('acquire.cpp' if L==12 else 'fresh%d.cpp'%L).read_text().split('int main')[0]
 s=s.replace('constexpr int M=MOD;', 'int M,S;double sixth,peak;').replace('constexpr int S=','// site count: ')
 s=s.replace('using Field=array<double,S>;','struct Field:vector<double>{Field():vector<double>(S){}};')
 s=s.replace('int to[S][6][3];','vector<array<array<int,3>,6>> to;').replace('Graph(int flip){','Graph(int flip):to(S){')
 s=s.replace('(twist==3?(x*x)%5:twist*x)','(twist*x)').replace('(z+120)%M','(z+100*M)%M').replace('(z+252)%M','(z+100*M)%M')
 s=s.replace('if(abs(eps*gn*s.u[i])>=1)abort();','peak=max(peak,abs(eps*gn*s.u[i]));if(peak>=1)abort();').replace('-pow(eps,4)*pow(b,5)/gn','-sixth*pow(eps,4)*pow(b,5)/gn')
 s+='''int main(){
  double h,gamma;
  cout<<setprecision(17);
  while(cin>>M>>twist>>h>>gamma>>sixth){
   S=NUM*M;Graph world(0);peak=0;
   int p=no(5,4,3,0);
   for(int sign:{1,-1}){
    State s{};s.u[p]=sign*h;
    for(int i=0;i<2;i++){world.advance(s,i,gamma);cout<<s.u[p]<<" ";}
   }
   cout<<peak<<endl;
  }
 }
'''.replace('NUM',str(L*L*(12 if L==12 else 10)))
 return s
if __name__=='__main__':
 rows=jobs();output=[None]*len(rows)
 with tempfile.TemporaryDirectory()as t:
  for L in [12,14,18]:
   exe=t+'/trial'
   subprocess.run(['c++','-std=c++17','-O3','-I.','-x','c++','-','-o',exe],input=code(L),text=True,check=True)
   ids=[i for i,j in enumerate(rows)if j[1]==L]
   args=''.join(' '.join(map(str,rows[i][2:]))+'\n'for i in ids)
   raw=subprocess.check_output([exe],input=args,text=True).splitlines()
   for i,line in zip(ids,raw,strict=True):
    _,L,m,q,h,gamma,sixth=rows[i]
    pos1,pos2,neg1,neg2,peak=map(float,line.split())
    output[i]=[L,h,pos1,pos2,neg1,neg2];rows[i]=[*rows[i],peak]
 Path('records.json').write_text(json.dumps(output,separators=(',',':')))
 Path('keys.json').write_text(json.dumps(rows,separators=(',',':')))
