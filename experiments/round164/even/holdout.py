from run import *
def jobs():
 for b in range(6):
  for a in (0,1,-1):
   yield f'h{a}_{b}',(4,a,b,.032,-1.102,2.77-.341*b)
 yield 'h1_absent',(4,1,-1,.032,-1.102,0.)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as tmp:
  exe=tmp+'/six'
  sp.run(['c++','-O3','-std=c++17','-ffp-contract=off','six.cpp','-o',exe],check=True)
  for key,j in jobs():
   y=sp.check_output([exe],input=' '.join(map(str,j))+'\n',text=True)
   r=[list(map(float,line.split()))for line in y.splitlines()]
   assert len(r)==9
   Path(key+'.json').write_text(json.dumps([j,r]))
   print(key,r[3][:7],flush=True)
