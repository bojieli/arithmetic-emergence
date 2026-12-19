#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for host in cloudml cloudml2;do
 COPYFILE_DISABLE=1 tar cf - energy.py|mier-connect ssh "$host" -- 'set -e;cd /dev/shm/r1156;tar xf -;python3 -c "import glob,numpy as np;from energy import energy;p=glob.glob(\"k?.tmp\")[0];k=int(p[1]);v=.5 if k==1 else .3;W=70 if k==1 else 140/(1+np.sqrt(5));actual=np.fromfile(p,count=1)[0];ref=energy(v,h=.5,width=W,harmonic=k);print(p,actual,ref,actual/ref-1);assert abs(actual/ref-1)<1e-10"'
done
