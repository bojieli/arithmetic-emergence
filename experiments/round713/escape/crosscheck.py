from compare import *
def check(tag):
    print('case onset/radius main second peak above threshold at onset, nearest bin offset vs r400 and matched count')
    for on in (400,1200,2400,3200):
        _,F=get(tag,on)
        B=F[(F[:,0]>=250000)&(F[:,1]<=1250000)&(F[:,3]==0)&(F[:,4]==0)]
        x=B[B[:,2]==on]
        y=B[B[:,2]==400]
        df=np.pi/65536
        print(tag,on)
        print('start/1e3 peak400 peakOnset bins_apart H400 Honset peak_fraction')
        for a,b in zip(x,y):
            print(int(a[0]/1000),*['%.7g'%q for q in [-b[11],-a[11],abs(a[11]-b[11])/df,b[8]*1e5,a[8]*1e5,a[12]/a[8]]])
        print('matched frequencies within 2 bins',np.count_nonzero(abs(x[:,11]-y[:,11])<2.1*df),'of',len(x))
if __name__=='__main__':
    check('npair')
    check('nsel')
