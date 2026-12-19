from pathlib import Path
import math,subprocess,tempfile
from array import array
src=Path('../../round101/phase/meet.cpp')
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/meet'
 subprocess.run(['c++','-O3','-std=c++17',str(src),'-o',exe],check=True)
 def run(k):
  rows=[f'{.342+math.tau*k*a/5} .731 .342 .342 0 3\n' for a in range(-1,5) for b in range(-1,5)]
  return array('d',subprocess.check_output([exe,'84','1'],input=''.join(rows).encode()))
 ref=run(0)
 for k in range(1,5):
  e=0;different=0
  obs=run(k)
  for b in range(1,5):
   for a in range(5):
    other=a*(b-k)*pow(b,-1,5)%5
    different+=a!=other
    i=((a+1)*6+b+1)*588;j=((other+1)*6+b+1)*588
    e=max(e,max(abs(x-y) for x,y in zip(obs[i:i+588],ref[j:j+588])))
  print(k,different,e)
