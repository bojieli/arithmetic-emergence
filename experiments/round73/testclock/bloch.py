from resonance import *
import subprocess,tempfile
def main():
 n=40;r=resonant(n);k=tau/n;bg=prepare(n);items=[];raw=''
 for phi in [.0,.0125,.025,.05,-.05]:
  info,f=bg(phi)
  for delta in [0.,.001]:
   q=r['q']+delta
   p=previous(lam(q));b=previous(C-lam(q+k)).conjugate()
   c=complex(*r['initial'])
   raw+=f'{n} {q} {p.real} {p.imag} {b.real} {b.imag} {c.real} {c.imag}\n'+''.join(f'{x} {y}\n' for row in f for x,y in row)
   items.append(dict(phi=phi,delta=delta,predicted_log_growth=32768*phi*r['real_splitting'] if not delta else None))
 with tempfile.TemporaryDirectory() as b:
  f=Path(b)/'bloch'
  subprocess.run(['c++','-O3','-std=c++17','bloch.cpp','-o',str(f)],check=True)
  lines=subprocess.check_output([str(f)],input=raw,text=True).splitlines()
 assert len(lines)==len(items)*9
 for i,t in enumerate(items):
  v=[list(map(float,s.split())) for s in lines[9*i:9*i+9]]
  t['readings']=v;t['observed_log_growth']=log(v[-1][1]/v[0][1])
  print(t['phi'],t['delta'],t['predicted_log_growth'],t['observed_log_growth'],v[-1][1:])
 Path('bloch.json').write_text(json.dumps(items,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
