import numpy as np
def error(p,x):
    return np.linalg.norm(p-x)/np.linalg.norm(x)
def dot(p,x):
    return np.dot(p,x)/np.linalg.norm(x)/np.linalg.norm(p)
for D,h in [(100,'.1'),(180,'.1'),(280,'.1'),(280,'.05')]:
    gpu=np.loadtxt(f'../../round710/relay/{D}_{h}.txt')
    gpu=gpu[(gpu[:,0]>=D)&(gpu[:,0]<=D+20)]
    b,p,m=gpu[:,1:].reshape(len(gpu),5,3).transpose(2,0,1)
    born=np.loadtxt(f'data/b_{D}_{h}.txt')[-201:]
    rec=np.loadtxt(f'data/n_{D}_{h}.txt')[-201:]
    print('D,h',D,h,'baseline verification',error(rec[:,4],b[:,0]),'linear receiver distortion',error(.03*born[:,3],b[:,0]),'cosine',dot(.03*born[:,3],b[:,0]),'half receiver distortion',error(.015*born[:,3],b[:,2]))
    print('odd ratio',np.max(abs((p-m)[:,0]/2))/np.max(abs(((p+m)/2-b)[:,0])))
    if D==280 and h=='.1':
        series=np.loadtxt('series.txt').reshape(6,201,5)
        print('GPU check',error(series[0,:,3],((p+m)/2-b)[:,0]))
        for i,a in enumerate(series):
            amp=.03*2**(-i)
            pred=amp**3*born[:,1]; ref=a[:,3]
            print('A=B',amp,'error',error(pred,ref),'receiver distortion',error(amp*born[:,3],a[:,2]),'cosine',dot(pred,ref),'peak',np.max(abs(ref)),'odd',np.max(abs(a[:,4])))
