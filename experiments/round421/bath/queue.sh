#!/bin/bash
# R421 continuation queue (CPU; no GPU was free for the whole lane).
cd /public-tools/r421
export OMP_NUM_THREADS=1
echo "=== Q1 chi-scan of the long-wave self-energy ==="; date
cat jobs3.txt | xargs -P 24 -n 1 python3 run.py > q1.log 2>&1
echo "=== Q2 full 3D lattice: chi and drift outside the plane-symmetric sector ==="; date
for a in "t3_cold_L20 20 cold 1e-6 200" "t3_cold_L30 30 cold 1e-6 200" \
         "t3_cold3_L20 20 cold3 1e-6 200" "t3_cold3_L30 30 cold3 1e-6 200" \
         "t3_rad2_L20 20 rad2 1e-6 200" "t3_rad4_L20 20 rad4 1e-6 200" \
         "t3_rad2_L40 40 rad2 1e-6 200" "t3_cold_L20_e4 20 cold 4e-6 200" \
         "t3_cold_L20_dt2 20 cold 1e-6 200 0.025"; do
  OMP_NUM_THREADS=8 python3 lat3.py run $a >> q2.log 2>&1
done
echo "=== Q3 drift volume scaling to larger boxes ==="; date
for L in 8000 16000; do
  OMP_NUM_THREADS=4 python3 -c "
import sys, json, numpy as np, lat as LT
L=$L; lt=LT.Lat(L,1.0); rng=np.random.default_rng(421)
q=np.zeros((L,5))
for b in range(5):
    w2,md=lt.charge_mode(0.0,1,which=b); q+=lt.place(0.0,md,1.0,phase=rng.uniform(0,2*np.pi))
e=(np.mean(q*lt.M(q))+np.mean(q*lt.G(q)))/2.; q*=np.sqrt(1e-6*(1000./L)/e)
p=np.zeros_like(q); dt=.05; nst=int(300/dt); a=lt.force(q); ts=[];mq=[]
for i in range(nst+1):
    if i%50==0: ts.append(i*dt); mq.append(q.mean())
    if i==nst: break
    p+=.5*dt*a; q+=dt*p; a=lt.force(q); p+=.5*dt*a
ts=np.array(ts); mq=np.array(mq)
c=np.linalg.lstsq(np.vstack([np.ones_like(ts),ts,ts*ts]).T,mq,rcond=None)[0]
print('L=$L total-energy-fixed drift d2<q>/dt2 =', 2*c[2])
" >> q3.log 2>&1
done
echo "=== Q4 Gauss contrast at more radii and amplitudes ==="; date
for e in 1e-9 3e-8; do OMP_NUM_THREADS=4 python3 gauss.py $e 2000 > gauss_$e.txt 2>&1; done
echo "=== Q5 3D radial: wave parameters, species, resolutions ==="; date
i=0
for w in ".01 .3 120 25" ".04 .3 120 25" ".02 .6 120 25" ".02 .15 120 25" ".02 .3 60 15"; do
  i=$((i+1)); ./mass2 1 1 0 .25 .05 src1/profile20.bin $w > rad/W$i.dat 2>&1
  ./mass2 1 0 0 .25 .05 src1/profile20.bin $w > rad/X$i.dat 2>&1
done
./mass2 2 1 0 .25 .05 src2/profile20.bin .02 .3 120 25 > rad/BF.dat 2>&1
./mass2 1 1 0 .0625 .0125 src1/profile20.bin 0 0 0 1 > rad/H8.dat 2>&1
echo "=== Q6 chi of the massive band at finer h and momentum ==="; date
OMP_NUM_THREADS=8 python3 -c "
import numpy as np, lat as LT
print('h      qb*5/pi   omega^2        chi=M/(M+G)')
for h in (1.0,0.5,0.25,0.125):
    lt=LT.Lat(1000,h)
    for j in range(0,101,10):
        qb=2*np.pi*j/1000.
        w2,md=lt.charge_mode(qb,1,which=0)
        f=lt.place(qb,md,1.0,0.0)
        ch=np.mean(f*lt.M(f))/np.mean(f*(lt.M(f)+lt.G(f)))
        print('%-6g %7.3f  %.8e  %.10f'%(h,qb*5/np.pi,w2,ch.real))
" > q6.txt 2>&1
echo "=== queue done ==="; date
