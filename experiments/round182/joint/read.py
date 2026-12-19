import math
import cmath
D=math.tau/5
def read(r,slot,ch):
 j=9+slot*9
 I,V,A,B=[complex(*r[t:t+2])for t in range(j,j+8,2)]
 z=V if ch else I
 phase=2*cmath.phase(z*A*B.conjugate())/D
 amp=abs(V)if ch else abs(I)/r[j+8]
 good=amp>(1e-12 if ch else 1.024e-9)and min(abs(A),abs(B))>1e-6 and(ch or r[j+8]>1e-6)
 return [int(3*round(phase)%5)if good else 5,amp,abs(A),abs(B),phase]
