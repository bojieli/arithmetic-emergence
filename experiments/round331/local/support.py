from law import *
def fft(a):
 n=len(a)
 if n==1:return a
 e=fft(a[::2]);o=fft(a[1::2])
 return [e[i%(n//2)]+exp(-2j*pi*i/n)*o[i%(n//2)]for i in range(n)]
N=1024
for mode,bound in [(2,224),(3,480)]:
 p=[.79,0.,2.02,-.94];q=[1.17,-1.53,1.98,-.82]
 data=[]
 for m in range(N):
  p[1]=2*pi*m/N
  a=raw(2,p,q,mode)[0]
  data.append([a[i][j]*(exp(.5j*(p[1]-q[1]))if(i==1)!=(j==1)else 1)for i in range(4)for j in range(i,4)])
 for i,row in enumerate(zip(*data)):
  y=list(map(abs,fft(row)))
  tail=max(y[bound+1:N-bound])/max(y)
  print(mode,i,bound,tail)
  assert tail<1e-9
