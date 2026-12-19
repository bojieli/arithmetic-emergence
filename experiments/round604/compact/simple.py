from carrier import *
def learn(labels,raw):
    data=[]
    for i,c in enumerate(labels):
        for t in range(0,121,10):
            y=raw[t:t+361,1,i]
            freq=analytic(y)
            # Recover start by circularly aligning with the same fitted-frequency sinusoid
            data.append((freq,t,c['distance']))
    data=np.array(data)
    k=(data[:,0]-.392)*1e4
    # Marginalize unknown origin. Training data span t uniformly.
    coef=np.polyfit(k,data[:,2],2)
    return lambda y:np.polyval(coef,(analytic(y)-.392)*1e4)
if __name__=='__main__':
 p,x=known();f=learn(p[:15],x[...,:15])
 for t in (0,30,60,90,120):
    print(t,[float(round(f(x[t:t+361,1,i])-p[i]['distance'],5)) for i in range(15,20)])
