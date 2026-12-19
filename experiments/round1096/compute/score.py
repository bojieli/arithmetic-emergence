from model import *
import csv
def scorelaw(j,key,writer,sw):
    x=np.load(f'{j}_{key}.npy')
    z=np.load(f'{j}_{key}_fine.npy')
    y=old(j)
    det=fit(x)
    fn=fit(y)
    a=test(x[24:],det)
    b=test(x[24:],fn)
    delta=test(x[refine],det)-test(z,det)
    e=parity(x[24:])
    f=parity(y[24:])
    for k,t in enumerate(a):
        sw.writerow([j,key,k+24,t.mean(),b[k].mean(),*t])
    score=[a[:64].mean(),a[64:].mean(),b[:64].mean(),b[64:].mean()]
    metrics=[*score,min(a[:64].mean(0)),min(a[:64].mean(1)),np.linalg.norm(e,axis=1).mean(),relative(e,f),np.mean((x-y)**2)**.5,relative(parity(x[refine]),parity(z)),max(abs(delta.mean(1))),det[1]@fn[1]]
    writer.writerow([j,key,*metrics])
    print(j,key,*np.round(metrics,6))
with open('scores.csv','w')as h,open('scenarios.csv','w')as p:
    w=csv.writer(h);sw=csv.writer(p)
    header='id law fresh old nativeFresh nativeOld minSign minLaunch meanNorm parityError rmsNative fineParity maxFineDelta cosDetector'
    print(header);w.writerow(header.split())
    sw.writerow('id law setting own native mm mp pm pp'.split())
    for j in [55,67]:
        for key in keys+['ordered']:
            if Path(f'{j}_{key}_fine.npy').exists():scorelaw(j,key,w,sw)
