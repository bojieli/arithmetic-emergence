set -eu
d=$(ssh cloudml 'mktemp -d')
tar cf - radial.py score.py |ssh cloudml "cd $d; tar xf - 2>/dev/null; OPENBLAS_NUM_THREADS=1 python3 radial.py" >radial.txt
ssh cloudml "python3 -c 'import numpy as np,sys; z=np.loadtxt(sys.stdin); 
for rise in [0,24,64]:
 a=z[z[:,3]==rise]; print(rise,len(a),np.sum(a[:,0]==a[:,5]),np.array([[np.sum((a[:,0]==i)&(a[:,5]==j)) for j in range(2,6)] for i in range(2,6)]))
b=z[z[:,3]==0];print(b[:,-1].min(),b[:,-1].max(),np.max(abs(b[b[:,1]==.25,-1]-b[b[:,1]==.5,-1])))'" <radial.txt |tee radial_summary.txt
