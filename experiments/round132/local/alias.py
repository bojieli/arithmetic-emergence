from score import *
def audit():
 raw=array('d',Path('point.bin').read_bytes())
 if sys.byteorder!='little':raw.byteswap()
 ix=0
 for (L,q),jobs in pointgroups():
  for a,b,k,g,mu,n in jobs:
   v=raw[ix:ix+20*L];ix+=20*L
   if q!=1 or a!=-1 or b!=-1 or mu!=.05:continue
   values=[]
   for i in range(L):
    w=[v[j*L*4+4*i:j*L*4+4*i+4] for j in [0,2,4]]
    e=[sum(x[:3]) for x in w]
    values.append((-(e[2]-2*e[1]+e[0])/.05**2-1j*(w[2][3]-w[0][3])/.1)/c2)
   f=[sum(y*cmath.exp(-1j*math.tau*i*r/L) for i,y in enumerate(values))/L for r in range(L)]
   print('L',L,'local',abs(values[0]),'plus/minus five',abs(f[5]+f[-5]),'remainder',abs(values[0]-f[5]-f[-5]),'max forbidden',max(abs(v) for j,v in enumerate(f) if j%5))
if __name__=='__main__':audit()
