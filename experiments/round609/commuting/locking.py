from pathlib import Path
s=Path('shear.py').read_text().split('for label')[0]
s=s.replace(' J=G+',' J0=G+').replace(' J=J.tolil()',' J=J0.tolil()')
exec(s+'''
 phase=U.copy();phase[:,0]=0
 for j in range(1,N+1):
  phase[:,2*j-1]=-j*U[:,2*j]
  phase[:,2*j]=j*U[:,2*j-1]
 P=phase.ravel();v=(W*phase).ravel()
 pin=sp.coo_matrix(([1.],([idx],[idx])),shape=G.shape)
 compensated=(J.tocsc()-pin)@P
 adj=P-sp.linalg.spsolve(J.tocsc(),compensated,permc_spec='NATURAL')
 kraw=h*v@compensated
 kcorr=h*v@((J.tocsc()-pin)@adj)
 e=sum(2*h*np.sum(abs(sum(a[t]*a[j-t] for t in a if j-t in a))**2*r[:,None]**2)*sq*j*j/4 for j in range(5,2*N+1,5))
 print('phase',label,q,N,'direct curvature',e,'raw',kraw,'projected',kcorr,'gamma',np.sqrt(abs(kcorr/Qp)),'timescale',np.sqrt(abs(Qp/kcorr)))
''')
for label in ['mixed','weak']:
 for q in [0,1,2]:
  for N in [4,5]:calculate(label,q,N)
