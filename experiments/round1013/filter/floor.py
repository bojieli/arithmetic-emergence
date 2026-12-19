from score import *
for family in (999,1008):
 for hold in ['loaded','stripped']:
    z=[]
    for q in ('lmp' if family==999 else 'lp'):
        a,p,m=rec(family,q,hold,.0625)
        inv=CubicSpline(proj(a),np.arange(len(a)))
        even=.5e6*(inv(proj(p))+inv(proj(m))-2*np.arange(len(a)))
        # lower convex envelope of 81-frame age shift versus lag at mean lag D
        means=np.array([even[2096-j:2177-j].mean()for j in range(301)])
        x=np.arange(151)[:,None]; y=np.arange(150,301)
        w=(150-x)/np.maximum(y-x,1)
        mix=(1-w)*means[x]+w*means[y]
        lower=mix.min();upper=mix.max()
        bound=max(0,lower,-upper)
        print(family,hold,q,'even min max',round(lower,4),round(upper,4))
        z.append(bound)
    print('RMS lower bound for signed means',round(np.mean(np.square(z))**.5,3))
