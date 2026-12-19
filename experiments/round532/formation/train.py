from pilot import *
from scipy.optimize import least_squares
names=['stand','narrow','wide','rot','ell01','ell05']+[q+str(n) for q in ('random','low','mix') for n in [101,102,103]]
m=.41562693777745
def fit():
    data=[]
    for k,tag in enumerate(names):
        y=np.load('../../round525/clock/data/'+tag+'.npz')['y']
        u,a=fields(y,1)
        for b in range(12000,50000,4000):
            data.append([k,b,rate(u[(u>=b)&(u<b+2000)]),*features(y,b)])
    arr=np.array(data)
    np.savetxt('training.txt',arr)
    return arr
def learn(arr):
    k,b,t,E,F,R,A,B,C,D,H=arr.T
    w=m*(1-.75*np.sqrt(3/np.pi)*B/(4*np.pi))
    def regress(*x):
        X=np.stack([np.ones(len(k)),*x],axis=1)
        def model(train):
            return least_squares(lambda a:(X[train]@a-t[train])/.0004,np.r_[.41,np.zeros(len(x))],loss='soft_l1').x
        out=np.zeros_like(t)
        for z in np.unique(k):
            out[k==z]=X[k==z]@model(k!=z)
        return model(k>=0),out
    for name,args in {'E50':[E],'E100':[F],'A':[A],'B':[B],'gauss':[B-C*0],'pairs':[A,B],'shell':[E,F],'gaussian2':[A,F],'compact':[E,B],'center':[E,F,R]}.items():
        a,v=regress(*args)
        if name=='gauss':v=w
        err=np.abs(v-t)
        print(name,a,np.median(err),np.median(err[(k>=6)&(k<9)]),np.median(err[(k>=6)&(k<9)&(b<20000)]),sum(err<.0004))
    print('median all',np.median(t),'random',np.median(t[(k>=6)&(k<9)]),'random first',np.median(t[(k>=6)&(k<9)&(b==12000)]))
if __name__=='__main__':learn(fit())
