from scores import *
for q in ['weak','mixed','pure']:
    for w,s in [(80,1),(120,1),(160,1),(240,2)]:
        z,B=load(q,w,s)
        k=s*450
        pair=np.array([k-210*s,k,k+210*s,k+210*s+w//2,880*s,960*s])
        x=z[:,0]-.5*B+.046*z[:,1]
        m=z[k,1]
        y=z[k:,1]-m
        print(q,w,'H increments from midpoint at t3, end of final edge, start/end averaging',*(z[pair[2:],1]-m).round(2))
        late=z[s*880:]-z[k]
        post=z[s*880:]-z[pair[3]]
        first=z[k]-z[pair[3]]
        print('H2 mean',late[:,1].mean(),'at clear',-first[1],'late drift',post[:,1].mean(),'late A drift',post[:,0].mean(),'A+.046H drift',post[:,0].mean()+.046*post[:,1].mean())
