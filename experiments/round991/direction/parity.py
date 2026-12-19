from analyze import *
def symmetric(x):
    a=x.reshape(len(x),5,5,5)
    b=(-np.arange(5))%5
    return ((a+a[:,b][:,:,b])/2).reshape(len(a),125)
def block(z,a,q):
    r=intrinsic(z,a,q,1,coeff(q))
    y=CubicSpline(V.phase(a),T)(V.phase(z))-T
    return 1e6*np.column_stack([y,r[0],r[1]])
def parity(q):
    i=T[480:681]
    def slope(x):return np.polyfit(i,x[i],1)[0]
    labels=['plus','minus']
    rest=load('rest',q)[:,1]
    vals={}
    for tag in labels:
        z=load(tag,q)[:,1]
        a=symmetric(rest)
        h=symmetric(z)
        vals[tag]=np.stack([slope(block(z,rest,q)),slope(block(h,a,q))])
        v=slope(trend(tag,q)-trend('rest',q))
        print(q,tag,'raw symmetric rates overlap project corrected',vals[tag].round(5),'pred',-1e6*v*v/(1+np.sqrt(1-v*v)))
        print('odd relative intensity k2',np.mean(np.sum(abs(V.mode(z-h,2)[i])**2,1)/np.sum(abs(V.mode(z,2)[i])**2,1))*1e6,'vs rest',np.mean(np.sum(abs(V.mode(rest-a,2)[i])**2,1)/np.sum(abs(V.mode(rest,2)[i])**2,1))*1e6)
    print('even rate',((vals['plus']+vals['minus'])/2).round(4),'odd rate',((vals['plus']-vals['minus'])/2).round(4))
if __name__=='__main__':
    for q in sys.argv[1]:parity(q)
