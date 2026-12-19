"""Exact continuum launch integrals for the five-cycle sector."""
import numpy as np
from pathlib import Path
from csv import writer
m=np.sqrt((1-np.cos(2*np.pi/5))/4)
W=70;v=1/np.sqrt(5);g=np.sqrt(1.25)
A=.009208151015845567
def energy(a,l,k,om,u):
 I=a*a*np.pi**1.5*W*W*l
 H=.25*I*(om**2+k**2+m**2+1/W**2+(1+u*u)/(2*l*l))
 H+=I*a*a*(1-np.cos(4*np.pi/5))/(256*2**1.5)
 P=.5*I*(om*k+u/(2*l*l))
 return H,P,np.sqrt(H*H-P*P),P/H,I*om
params={'1159':(A,W,0,m,0),'1174':(A,W,m/2,m,0),'1182':(A,W,m/2,g*m,0),'1185':(A,W/g,m/2,g*m,v),'1187':(A/np.sqrt(g),W,m/2,g*m,0),'1194':(A,W/g,m/2,g*m,0)}
H0,_,_,_,Q0=energy(*params['1159'])
with open('invariant.csv','w') as f:
 w=writer(f)
 w.writerow('round E P invariant bulkSpeed currentRatio invariantRatio Edisc Edisc_E0 lateE100'.split())
 for r,args in params.items():
  H,P,M,U,J=energy(*args)
  d=Path('../../round'+r+('/space/compact/rest.npz' if r=='1159' else '/light/compact/axial.npz'))
  row=[r,H,P,M,U,J/Q0,M/H0]
  if d.exists():
   t=np.load(d)
   if r=='1159':E0=t['total']
   row.extend([t['total'],t['total']/E0,np.median(t['energies'][60:,1])/t['total']])
  w.writerow(row);print(*row)
