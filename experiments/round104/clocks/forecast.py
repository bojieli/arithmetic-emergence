from settings import *
def coefficient_pair(r,q):
 z=design(r,q)
 beta=coefficient(r,q)
 return dict(r=r,q=q,beta=beta,nu=z['moving'],static=beta/z['frequency'])
def rest():
 a,b=[coefficient_pair(r,0.) for r in (1,2)]
 return dict(components=[a,b],ratio=a['static']/b['static'])
def phase_forecast(r,q,nu,v,I):
 b=coefficient(r,q)
 return dict(beta=b,phase=b*I,lapse=(1-v*v)*b/nu)
def match_error(R):return abs(R-1)/(R+1)
if __name__=='__main__':print(rest())
