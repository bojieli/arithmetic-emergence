from pathlib import Path
import tempfile,subprocess as sp
def change(s,a,b):
 assert a in s
 return s.replace(a,b)
def build():
 out=Path('ellipse')
 out.mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory()as tmp:
  p=Path(tmp)
  for f in ('modes.hpp','finite.cpp','forecast.cpp','evolve.cpp'):
   s=Path(f).read_text()
   if f=='modes.hpp':
    s=change(s,'x=.22*r*cos(t);y=kind==2?0.:.22*r*sin(t);','x=r*(.037+.185*cos(t)+.043*sin(t));y=r*(-.053+.158*sin(t));')
   else:s=change(s,'for(int kind:{0,1,2})' if f!='finite.cpp'else'for(int kind:{0,2})','for(int kind:{0})')
   if f=='finite.cpp':s=change(s,'X=-.22*r*sin(t),Y=kind==2?0.:.22*r*cos(t)','X=r*(-.185*sin(t)+.043*cos(t)),Y=r*.158*cos(t)')
   if f=='evolve.cpp':
    s=change(s,'{1,2,4,8}','{1,4}');s=change(s,'{128,512,2048,8192,32768}','{8192,32768}')
   (p/f).write_text(s)
  for n in ('forecast','finite','evolve'):
   sp.run(['c++','-O3','-std=c++17',str(p/(n+'.cpp')),'-o',str(p/n)],check=True)
   with (out/(('raw'if n=='evolve'else n)+'.txt')).open('w')as g:
    sp.run([str(p/n)],stdout=g,check=True)
if __name__=='__main__':build()
