from forecast import *
def calibration():
    z=get(540,'cut');p=get(540,'mirror');n=get(544,'minus');o=get(547,None,'centered')
    i=get550('ii')
    F=(p-n)/2;G=i-(p+n)/2
    P=(p+n+2*o)/4-z;C=(p+n-2*o)/4
    return z,F,G,P,C
def get550(k):
 return np.array([float(row['calibrated']) for row in csv.DictReader(open('timing.csv')) if row['label']==k]).reshape(5,3)
def predict(L,R):
 z,F,G,P,C=calibration()
 return z+(L+R).real*F/2+(L+R).imag*G/2+(abs(L)**2+abs(R)**2)*P/2+(L*R.conjugate()).real*C
if __name__=='__main__':
 for x in calibration():print(x.mean(0),x.std(0))
 for theta in [np.pi/3,-np.pi/2]:
    a=np.exp(1j*theta)
    for r in [1,a]:
        y=predict(a,r)
        print(a,r,y.mean(0),y.std(0),y[:,1])
