from run import *
P=law(.002)
for label in [0,50]:
 z=small[mulidx[:,label]]-1.4
 cov=[z@np.linalg.matrix_power(P,j)@z/len(z) for j in range(3)]
 f2=2*(cov[0]-cov[1])
 grad2=6*f2-2*(2*cov[1]-cov[2]-cov[0])
 print(label,'cov',cov,'f2',f2,'grad2',grad2,'lower',1.4-np.sqrt(cov[0]*f2/8),'upper',1.4-f2**2/(2*grad2),'coarse upper',1.4-f2/24)
 edges=small[mulidx[:,label]]
 # condition on middle bond. Past and future conditionally independent given present
 longitudinal=edges @ (2*(P@(edges**2)-(P@edges)**2)+4*(P@edges-edges)**2)/N
 den=longitudinal+4*1.4*f2
 print('denominator',den,'refined upper',1.4-f2**2/den)
