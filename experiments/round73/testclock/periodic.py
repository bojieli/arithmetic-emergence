from resonance import *
import subprocess,tempfile
def make():
 s=Path('bloch.cpp').read_text()
 s=s.replace('vector<double>a(8*n),b(8*n);','int period=n;n*=160;\n  vector<double>a(8*n),b(8*n);').replace('for(int i=0;i<8*n;i++){','for(int i=0;i<8*period;i++){')
 s=s.replace('Z e=polar(1.,q),h=polar(1.,5*q),f=polar(1.,-q),g=polar(1.,-5*q);','')
 s=s.replace('phase[i]=polar(1.,2*M_PI*i/n);','u[i]=polar(1.,q*i);p[i]*=u[i];phase[i]=polar(1.,2*M_PI*i/period)*u[i];')
 s=s.replace('e*x[','x[').replace('f*x[','x[').replace('h*x[','x[').replace('g*x[','x[')
 s=s.replace('z+=u[i];','z+=u[i]*polar(1.,-q*i);')
 s=s.replace('int j=i*8+(t%8);','int j=(i%period)*8+(t%8);')
 return s
def main():
 n=40;r=resonant(n);k=tau/n;bg=prepare(n)
 info,f=bg(.05)
 q=k*27/160
 p=previous(lam(q));b=previous(C-lam(q+k)).conjugate()
 c=complex(*r['initial'])
 data=f'{n} {q} {p.real} {p.imag} {b.real} {b.imag} {c.real} {c.imag}\n'+''.join(f'{x} {y}\n' for row in f for x,y in row)
 out=dict(N=6400,source_period=40,wave_index=27,q=q,phi=.05)
 with tempfile.TemporaryDirectory() as d:
  for code in ['bloch','periodic']:
   path=Path(d)/'p.cpp';exe=Path(d)/'p'
   path.write_text(Path('bloch.cpp').read_text() if code=='bloch' else make())
   subprocess.run(['c++','-O3','-std=c++17',str(path),'-o',str(exe)],check=True)
   out[code]=[list(map(float,x.split())) for x in subprocess.check_output([str(exe)],input=data,text=True).splitlines()]
   print(code,out[code][-1],flush=True)
 err=max(abs(a-b) for t,u in zip(out['bloch'],out['periodic']) for a,b in zip(t,u))
 print(err);out['max_difference']=err
 Path('periodic.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
