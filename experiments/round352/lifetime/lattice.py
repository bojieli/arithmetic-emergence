from evolve import *
s=Path('mode.cpp').read_text().replace('sin(r*w.real())/(r*w.real())','sin(r*2*asin(h*w.real()/2)/h)/(r*2*asin(h*w.real()/2)/h)')
with tempfile.TemporaryDirectory()as tmp:
 exe=tmp+'/mode';cpp=Path(tmp)/'lattice.cpp';cpp.write_text(s)
 sp.run(['c++','-O3','-std=c++17','-I.',str(cpp),'-o',exe],check=True)
 prepare(tmp,1.084)
 for line in Path('nodes.log').read_text().splitlines():
  if not line.startswith('wall'):continue
  N,R,h,wall,mu,w,*rest=map(float,line.split()[1:])
  row=list(map(float,sp.check_output([exe,*map(str,[N,R,h,w,1])],cwd=tmp).split()))
  print(N,R,h,*row[-2:],sum(row[-2:]))
