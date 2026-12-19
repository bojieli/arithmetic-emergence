from acquire import *
from math import pi
import cmath
def build_response(t):
 s=Path('modal.cpp').read_text()
 s=s.replace('bool approx=mode==1;','bool approx=true;')
 s=s.replace('V m{},mp{},s,S,g0;','V m{},mp{},s,S,g0,h{},hp{},dforce;')
 s=s.replace('S[i]=approx?s[i]:s[i]/hypot(1.,s[i]);','S[i]=h[i]-lap(h,i)/C; dforce[i]=-pow(eps,mode-1)*pow(s[i],mode);')
 s=s.replace('grad+=norm(df)+(approx?0.:norm(du)+2*ds*ds);','grad+=norm(df)+norm(du);')
 s=s.replace('swap(m,mp);swap(F,Fp);','for(int i=0;i<N;i++)hp[i]=2*h[i]-hp[i]+.04*(f*h[i]-lap(h,i)+dforce[i]-lap(dforce,i)/C); swap(h,hp); swap(m,mp);swap(F,Fp);')
 s=s.replace('for(int approx:{0,1,2})','for(int approx:{3,5})')
 src=t+'/correction.cpp'
 Path(src).write_text(s)
 exe=t+'/run'
 subprocess.run(['c++','-std=c++17','-O3',src,'-o',exe],check=True)
 return exe
def assess():
 tasks=[(a,b,d,.001,.1,.1,1,0,0,1) for d in [1,8] for a,b in [(-1,-1)]+[(2,b) for b in range(5)]]
 with tempfile.TemporaryDirectory() as t:
  exe=build_response(t)
  raw=array('d',subprocess.check_output([exe],input=(f'1 {len(tasks)}\n'+''.join(' '.join(map(str,j))+'\n' for j in tasks)).encode()))
 old=json.loads(Path('../../round125/joint/modal.json').read_text())
 new=json.loads(Path('modal.json').read_text())
 refs={};out=[]
 for k,(a,b,d,*rest) in enumerate(tasks):
  for j in [4,5]:
   corrections=[]
   for i in [0,1]:
    base=((2*k+i)*6+j)*15
    y=sum(raw[base+10:base+15])/5
    if a==-1:refs[(d,j,i)]=y
    corrections.append(y-refs[(d,j,i)])
   if a==-1:continue
   idx=next(idx for idx,r in enumerate(old) if r['q']==1 and r['g']==.001 and r['tag']=='main' and (r['a'],r['b'],r['d'],r['j'])==(a,b,d,j))
   measured=old[idx]['exact']['delta']-new[idx]['none']['delta']
   rel=abs(corrections[0]/measured-1) if abs(measured)>1e-22 else None
   print(a,b,d,j,measured,*corrections,rel)
   out.append(dict(a=a,b=b,d=d,j=j,quartic=corrections[0],sextic=corrections[1],measured=measured,rel=rel))
 return out
if __name__=='__main__':
 Path('leading.json').write_text(json.dumps(assess(),allow_nan=False)+'\n')
