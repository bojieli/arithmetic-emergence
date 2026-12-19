from carrier import *
e,Z=np.linalg.eigh(H[2])
for j in [0,1]:
 z=Z[:,j]*np.sign(Z[0,j]);O=e[j]**.5
 A=(v*v)@z
 Y=np.linalg.solve(H[2]-4*m*m*np.eye(5),-m*m*v*v-H[2]@(v*v)/2)
 W=np.linalg.solve(H[1]-(m-O)**2*np.eye(5),-(m*m+O*O)*v*z-H[1]@(v*z))
 # Direct coefficient extraction, all products pointwise, followed by averaging.
 direct=-1.5*(v*v*(H[2]@z)+2*v*z*(H[1]@v))-.5*(z*(H[2]@(v*v))+2*v*(H[1]@(v*z)))-1.5*H[0]@(v*v*z)
 cascade=-z*(H[2]@Y)-Y*(H[2]@z)-v*(H[1]@W)-W*(H[1]@v)-H[0]@(z*Y+v*W)
 result=(direct+cascade).mean()
 formula=(O*O+2*m*m)*A*(-1+2*m*m/(O*(O+2*m)))/5
 print('branch',j,'mass,projection,direct,cascade,total,formula',O,A,direct.mean(),cascade.mean(),result,formula)
 assert abs(formula-result)<1e-14
