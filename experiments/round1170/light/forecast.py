import sys
sys.path.insert(0,'../../round1156/refine')
from factorial import *
h=10/13
def trace(k):
 rows=[]
 for i,p in enumerate(cases[1][k]):
  if p=='./compact/k1':p='1156/refine/k1'
  rows.append(read(1,p)[0])
 return np.stack(rows)
U,T,X=map(trace,[0,1,2])
J=T+X-U
s=np.sqrt(.75);target=s*t
def compare(code,A):
 y=inv(*A)
 print(code,'matched',(slope(A[1])/slope(np.interp(target,t,A[0]))-1)*1e6)
 for gap in [1000,3000]:
  r=stats(y-target,target,gap)
  print(code,gap,'peak',r['worst'],r['i'],r['j'],'whole',r['whole'],'rms',r['rms'])
 return y
def mix(a,b,n):
 f=(1-h**n)/(1-.5**n)
 return a*(1-f)+b*f
def prediction():
 for n in [4,2]:
  y=compare('forecast'+str(n),mix(T,J,n))
  g=mix(inv(*T),inv(*J),n)
  print(n,'inverse gap',stats(g-y,target)['worst'])
if __name__=='__main__':prediction()
