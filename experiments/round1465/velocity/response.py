import numpy as np,math
k=np.arange(-8,9)
w=np.linalg.pinv(np.vander(k/8,11,increasing=True))[1]/4
old=np.array([0 if i==0 else 2*(-1.)**(int(i)+1)*math.comb(16,int(i)+8)/(i*math.comb(16,8)) for i in k])
for a in [old,w]:
 print('noise gain',np.linalg.norm(a))
 for m in [.4156269377774534,.3594356706798569]:print(m,'fractional bias',a@np.sin(k*.5*m)/m-1)
