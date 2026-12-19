from ledger import *
for D in (200,240):
    for T in (440,720):
        a,b,H,G=records(T,'tour','.04',D,36,'MW')
        print(T,D,'min phase steps',np.diff(a[:,:,6],axis=0).min(axis=0),np.diff(b[:,:,6],axis=0).min(axis=0),'phase end lags',b[-1,:,6]-a[-1,:,6])
        old=records(440,'tour','.04',D,36,'MW')
        if T==720:
            print('repeat Δ first 440',*[np.max(abs(q[:441]-r))for q,r in zip((a,b,H,G),old)])
        else:
            pair,iso,Hww,g=records(T,'tour','.04',D,36,'WW')
            print('same W source left minus right probe ppm',1.e6*np.max(abs(H[:,0]-Hww[:,0])), 'same receiver norm match',np.max(abs(iso[:,0,5]-b[:,1,5])))
