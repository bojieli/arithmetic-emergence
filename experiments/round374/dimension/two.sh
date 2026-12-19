set -eu
d=$(ssh cloudml 'mktemp -d')
(cd ../../round373; tar czf - pairsecond/tmain*dat pairbudget/tmain*dat imagecheck/twide*dat holdout/tholdout*dat -C ../round374/dimension score.py radial.py two.py) |ssh cloudml "cd $d; tar xzf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 two.py" >two.txt
ssh cloudml "python3 -c 'import numpy as np,sys; z=np.loadtxt(sys.stdin)
for gain in [0,1,.95,1.05]:
 for typ in [True,False]:
  a=z[((z[:,1]>0)==typ)&(z[:,6]==gain)]
  for b in [a,a[(a[:,4]==128)&(a[:,5]==240)]]:
   print(gain,typ,len(b),sum(b[:,0]==b[:,7]),np.max(np.min(b[:,8:],axis=1)))'" <two.txt |tee two_summary.txt
