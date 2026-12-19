from band import *
assert abs(corr-(3+math.sqrt(5))/8)<1e-12
assert max(abs(x-(math.sqrt(5)-1)/4) for x in q[1:])<1e-12
assert abs(4-band(0,1,1)[0]-(5-math.sqrt(5))/2)<1e-12
e=[]
for t in [0,.01,.05,.10,.18,.2]:
 h=1.e-5
 a=band(t,.998,.999)[1]
 b=(band(t+h,.998,.999)[0]-band(t-h,.998,.999)[0])/(2*h)
 e.append(abs(a-b))
assert max(e)<1e-8
print('overlap',corr,'derivative discrepancy',max(e))
