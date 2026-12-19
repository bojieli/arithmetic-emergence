from grow import *
v=c*c/T-1
# Transverse pair: positive area 1/3 of longitudinal positions middle, transverse pair inside same parent 2/3, their other transverse digit shared. Always X vs Y choices. 
z=(v[idx[0,0]]-v[idx[2,0]])**2
lower=T.min()*2/9*z.mean()/8
print('curl lower premium',lower,'speed min',np.sqrt(c*c+lower))
# independent sign upper via local divergence F
s=2/3*5/9*np.mean((T[0]-T[idx[0,0]])**2)+2/3*4/9*np.mean((T[0]-T[idx[2,0]])**2)
print('divergence minimum',s,'speed upper bound',np.sqrt(T.mean()-s/(12*T.max())))
