from identify import *
import json
# Reuse previous test inputs only. These are known labels, not part of the blind score.
ests={D:model(path) for D,path in paths.items()}
def classify(x,mode):
 errors={k:discrepancy(M,x,mode)[0] for k,M in ests.items()}
 order=sorted(errors,key=errors.get)
 return order[0],errors[order[0]],errors[order[1]]
for trial,truth in [('563/compact',260),('566/compact',260),('566/compact/far',300),('572/compact',290)]:
 data=np.load(f'../../round{trial}/blind.npz')['raw']
 print('known trial',trial,'D',truth)
 for mode in modes():
    if mode in ['snapshot','average']:continue
    vals=np.array([classify(x,mode) for x in np.moveaxis(data,-1,0)])
    print(mode,'choices',vals[:,0].astype(int),'RMS range',*np.round(1e6*np.array([min(vals[:,1]),max(vals[:,1])]),4),'max gap',np.max(vals[:,2]-vals[:,1]),'min ratio',min(vals[:,2]/vals[:,1]))
# Explicit geometry overlap between affine subspaces
for mode in ['direct','dipole','even','snapshot','average','short']:
 print('subspaces',mode)
 for i,j in itertools.combinations(ests,2):
    b,x=affine(ests[i]);a,y=affine(ests[j])
    X=representation(x,mode).reshape(-1,8);Y=representation(y,mode).reshape(-1,8)
    H=np.column_stack([X,-Y]);v=representation(a-b,mode).ravel()
    sol=np.linalg.lstsq(H,v,rcond=None)[0]
    sep=np.linalg.norm(H@sol-v)/np.sqrt(len(v))
    print(i,j,'dimension',np.linalg.matrix_rank(H),'distance',sep)
