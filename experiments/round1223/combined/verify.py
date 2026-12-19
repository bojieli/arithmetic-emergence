from run import *
from graph import *
import csv
trip=[]
for h,a,r,ab in cases():
 key=(h,a,r,ab)
 z=np.load(name(*key))['q']
 assert np.all(z[:,6]==z[:,10])
 assert max(abs(z[0,[7,11]]-.009208151015845567*a/2))<1e-14
 assert max(abs(z[0,[8,12,20]]))<1e-13
 assert np.max(abs(z[:,20]))<1
 assert np.all(z[:,17]>.3)
 p=np.load('../../round1221/memory/'+str(name(h,a,r,0)))['q']
 assert max(abs(z[:,6]-p[:,6]))<1e-10
 t=z[:,0]
 signal=[]
 for o in [7,11]:
  s=z[:,o]+1j*z[:,o+1]
  signal += [min(abs(s/s[0])), -np.unwrap(np.angle(s/s[0]))[-1]/t[-1]]
 t50=t[z[:,17]<.5]
 trip.append(dict(h=h,A=a,r=r,ab=ab,t50=t50[0] if len(t50) else '',max_leak=max(z[:,20]),amp1=signal[0],freq1=signal[1],ampC=signal[2],freqC=signal[3]))
with open('verify.csv','w') as f:
 wr=csv.DictWriter(f,fieldnames=trip[0]);wr.writeheader();wr.writerows(trip)
Y=j//5*5+(j+1)%5
J=edges(nx,Y)
for H in (M,J.T@J):
 print('central residual',np.linalg.norm(H@psi-psi*mc**2)/5)
w=abs(np.fft.fft(v)/5)**2
print('Commuting Y squared weights',w,'mass2',m**2+(1-np.cos(2*np.pi*np.arange(5)/5))/4)
