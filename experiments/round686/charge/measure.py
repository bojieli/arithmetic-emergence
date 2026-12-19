import numpy as np
def parts(x,a=30000,b=40000,stride=1):
 x=x[(x[:,0]>=a)&(x[:,0]<=b)][::stride]
 t=x[:,0]
 assert t[0]==a and t[-1]==b
 E,S,D,H,P,Q,J,A,U=x[:,9:18].T
 mean=lambda u:np.trapezoid(u,t)/(b-a)
 end=lambda u:(u[-1]-u[0])/(b-a)
 m=mean(E)
 return np.array([m,(mean(S)-m)/m,-end(D)/m,-mean(H)/m,(mean(S+H-E)+end(D))/m,mean(Q)/m-1,mean(A)/m-1,(mean(Q-S)-end(P))/m,(mean(J)+end(E))*(b-a)/m])
if __name__=='__main__':
 for lab in ('main','bare'):
    z=np.loadtxt('../../round682/charge/'+lab+'.txt')
    print('E S/E−1 endpoint stress remainder Q/E−1 A/E−1 gauss energy')
    for a,b in [(0,50),(0,500),(500,1500),(1500,2500),(2500,4000),(5000,10000),(10000,20000),(20000,30000),(30000,35000),(35000,40000),(30000,40000)]:
        print(lab,a,b,*parts(z,a,b).round(9))
    for s in (2,4,5,10,20,50):
        print(lab,'stride',s,*parts(z,stride=s).round(9))
