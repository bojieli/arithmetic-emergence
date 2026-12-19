from series import *
saved=pairs.copy()
def coefficient(a,b):
 pairs[3,:2]=a*saved[3,:2];pairs[3,2:]=b*saved[3,2:]
 X,V,proj=launch(3,11,1,1)
 return proj(derivatives(X,V)[4])/(a*b)
total=coefficient(1,1)
ordpart=(coefficient(2,1)-total)/3
centpart=(coefficient(1,2)-total)/3
assert np.linalg.norm(total-ordpart-centpart)<1e-15
k=-np.vdot(centpart,ordpart).real/np.vdot(centpart,centpart).real
print('ordinary,central,cosine,optimal signed multiplier,relative residual',np.linalg.norm(ordpart),np.linalg.norm(centpart),np.vdot(centpart,ordpart).real/np.linalg.norm(ordpart)/np.linalg.norm(centpart),k,np.linalg.norm(ordpart+k*centpart)/np.linalg.norm(total))
print(ordpart);print(centpart)
