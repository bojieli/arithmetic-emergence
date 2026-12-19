from ranging import *
def summary(name,rows):
    print(name)
    for label in set(x[2] for x in rows):
        arr=np.array([np.array(x[3:],float) for x in rows if x[2]==label])
        err=abs(arr[:,0]-arr[:,1])
        amp=arr[:,2]
        print(label,'D worst and hits, max amp, median RMS mismatch, unprojected, phase, nuisance, nuisance+offset, halfgap',err.max(),sum(err<1),amp.max(),np.median(arr[:,6:],axis=0))
if __name__=='__main__':
    rows=[l.split() for l in open('known.txt')]
    for name in ['563','566','572','566far']:summary(name,[x for x in rows if x[0]==name])
