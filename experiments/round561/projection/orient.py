from develop import *
from once import *
def classify(c,s):
    return np.argmin([np.linalg.norm(filter_t(s-c.z[:,:,i],(-.9,-.7))) for i in range(5)])
if __name__=='__main__':
    for reader in (empirical,projected):
        c=Once(reader)
        for s,d,L,R in samples():
            print(reader.__name__,[classify(c,s[:,:,j]) for j in range(5)])
