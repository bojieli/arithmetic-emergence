from acquire import *
import math
K0=.20890894205034952
C=12*(1+K0)
def test():
 rows=[]
 with tempfile.TemporaryDirectory() as t:
  exe=build(t)
  for d in [1,8]:
   N=50
   k=K0/d**2;D=k+25*(1+K0-k)
   lam=4*k*(2*math.sin(math.pi/5)**2+math.sin(2*math.pi/5)**2)
   for case in [2,3]:
    base=execute(exe,(0,1),[(-1,-1,d,0,N,0,1,case)])
    for c in [1,CSTAR]:
     v=execute(exe,(0,1),[(-1,-1,d,0,N,c,1,case)])
     a=-.04*c*c*D/N**2
     err=[]
     for power in [0,1,2]:
      pred=a*(1-lam/C)**power if case==2 else 0
      err.append(max(abs(v[i+627]-base[i+627]-pred*v[i+1]) for i in range(625)))
     rows.append(dict(d=d,c=c,probe=case,errors=err))
     print(rows[-1])
  projection=[(((x%5*5+y%5)*5+n%5)*5+z%5) for x in range(50) for y in range(10) for n in range(10) for z in range(25)]
  bigN=len(projection)
  for c in [1,CSTAR]:
   for b in [0,4]:
    j=(2,b,8,.001,50,c,8,1)
    tile=execute(exe,(0,1),[j])
    master=execute(exe,(1,1),[j])
    assert len(master)==9*(bigN+1)
    assert len(tile)==9*626
    diff=[]
    for tick in range(9):
     a=tick*626+1;g=tick*(1+bigN)+1
     diff.append(max(abs(master[g+i]-tile[a+proj]) for i,proj in enumerate(projection)))
    rows.append(dict(c=c,b=b,diff=diff,peak=master[-1-bigN]))
    print(rows[-1])
 return rows
if __name__=='__main__':
 Path('check.json').write_text(json.dumps(test(),allow_nan=False)+'\n')
