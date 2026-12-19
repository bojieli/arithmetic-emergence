from pathlib import Path
import sys
exec(Path('long.py').read_text().split('raw=')[0])
prefix='fold'
x,y=np.indices((5,5));i=np.arange(25);opp=((-x)%5*5+(-y)%5).ravel()
cl=(np.searchsorted(i[i<=opp],np.minimum(i,opp))[:,None]*5+np.arange(5)).ravel()
rep=np.unique(cl,return_index=True)[1]
assert np.array_equal(f[:,rep][:,cl],f)
nb=np.sort(cl[idx[:,1:]],1)
assert np.array_equal(nb[rep][cl],nb)
f=f[:,rep]
idx=cl[idx[rep]]
code='raw='+Path('long.py').read_text().split('raw=')[1]
exec(code.replace('./long','./fold').replace('T+1,2,125)','T+1,2,65)[:,:,cl]').replace("fn=f'","fn=f'fold_"))
