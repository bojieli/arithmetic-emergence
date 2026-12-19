set -eu
for host in cloudml4 cloudml5; do
 ssh "$host" 'cd /public-tools/r488/runs && python3 -' <<'PY' > "$host.npz"
import glob,sys,numpy as np
arr={}
for file in glob.glob('*_initial.npy'):
 W=((np.load(file).reshape(-1,5,5,5)-1)@np.exp(4j*np.pi*np.arange(5)/5)).transpose(0,2,1)
 arr[file[:-4]]=W
np.savez_compressed(sys.stdout.buffer,**arr)
PY
done
