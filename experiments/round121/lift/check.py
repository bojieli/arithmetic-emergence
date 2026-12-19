from acquire import *
import math
def compare():
 tests=[]
 projection=[(((x%5*5+y%5)*5+n%5)*5+z%5) for x in range(50) for y in range(10) for n in range(10) for z in range(25)]
 bigN=len(projection)
 with tempfile.TemporaryDirectory() as t:
  exe=build(t)
  other=t+'/ref'
  subprocess.run(['c++','-std=c++17','-O3','slow_ref.cpp','-o',other],check=True)
  for old in [0,1]:
   for b in [0,1,4]:
    j=(2,b,2,.001,old,8)
    tile=execute(exe,(0,1),[j])
    master=execute(exe,(1,1),[j])
    assert len(master)==9*(bigN+1)
    assert len(tile)==9*626
    diff=[]
    for tick in range(9):
     a=tick*626+1;g=tick*(1+bigN)+1
     diff.append(max(abs(master[g+i]-tile[a+proj]) for i,proj in enumerate(projection)))
    test=dict(old=old,b=b,diff=diff,peak=master[-1-bigN])
    if old:
     ref=subprocess.check_output([other],input=f'2 {b} 1 2 .001 .1 0\n'.encode()).decode().splitlines()
     errs=[]
     for line in ref:
      m=line.split()
      tick=int(m[0])
      if tick>8:continue
      u=master[tick*(1+bigN)+1:(tick+1)*(1+bigN)]
      for n in range(5):
       val=math.fsum(x for i,x in enumerate(u) if (i//25)%5==n)/(bigN//5)
       errs.append(abs(val-float(m[4+n])))
     test['referr']=max(errs)
    print(test,flush=True)
    tests.append(test)
 return tests
if __name__=='__main__':
 Path('check.json').write_text(json.dumps(compare(),allow_nan=False)+'\n')
