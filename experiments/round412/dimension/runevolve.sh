#!/bin/bash
# radial time-evolution batch; outputs ev_<tag>.txt
cd /public-tools/dim412
export OMP_NUM_THREADS=2
run(){ tag=$1; shift; nohup python3 evolve.py "$@" > ev_$tag.txt 2>&1 < /dev/null & }
# infrared test: lump placed in vacuum Y=1 with no scalar field, causally isolated box (R > T)
run ir_d1_J0.0139 1 3200 0.5 3000 vac:0.0139:12
run ir_d1_J0.003 1 3200 0.5 3000 vac:0.003:12
run ir_d2_J1.39 2 3200 0.5 3000 vac:1.3925:12
run ir_d2_J0.3 2 3200 0.5 3000 vac:0.3:12
run ir_d2_J0.3_h 2 3200 0.25 3000 vac:0.3:12
run ir_d2.5_J6.46 2.5 3200 0.5 3000 vac:6.4633:12
run ir_d3_J35.6 3 3200 0.5 3000 vac:35.566:12
run ir_d3_J112 3 3200 0.5 3000 vac:112.47:5
run ir_d3_J112_h 3 3200 0.25 3000 vac:112.47:5
run ir_d4_J5000 4 3200 0.5 3000 vac:5000:12
run ir_d5_J232080 5 3200 0.5 3000 vac:232080:12
# persistence of stationary solutions with a 2 percent amplitude kick, reflecting box
for w in 0.39 0.30 0.15; do run st_d3_w$w 3 300 0.5 3000 stat:112.47:5:$w:0.02; done
for w in 0.36 0.385 0.405; do for e in 0.02 -0.02; do run st_d4_w${w}_e$e 4 300 0.5 3000 stat:5000:12:$w:$e; done; done
run st_d4_w0.405_e0.02_h 4 300 0.25 3000 stat:5000:12:0.405:0.02
run st_d4_w0.405_e-0.02_h 4 300 0.25 3000 stat:5000:12:0.405:-0.02
for w in 0.38 0.408; do for e in 0.02 -0.02; do run st_d5_w${w}_e$e 5 300 0.5 3000 stat:232080:12:$w:$e; done; done
run st_d3.75_w0.40_e0.02 3.75 300 0.5 3000 stat:2320:12:0.40:0.02
run st_d3.75_w0.40_e-0.02 3.75 300 0.5 3000 stat:2320:12:0.40:-0.02
run st_d2_w0.35 2 300 0.5 3000 stat:1.39:12:0.35:0.02
run st_d1_w0.30 1 300 0.5 3000 stat:0.0139:12:0.30:0.02
# Gaussian packets in vacuum, below and above the charge threshold
run ga_d3_J60 3 3200 0.5 3000 gauss:60:12
run ga_d3_J20 3 3200 0.5 3000 gauss:20:30
run ga_d4_J700 4 3200 0.5 3000 gauss:700:12
run ga_d4_J1300 4 3200 0.5 3000 gauss:1300:12
run ga_d4_J3000 4 3200 0.5 3000 gauss:3000:12
run ga_d4_J6000 4 3200 0.5 3000 gauss:6000:12
run ga_d5_J20000 5 3200 0.5 3000 gauss:20000:13
run ga_d5_J150000 5 3200 0.5 3000 gauss:150000:13
run ga_d5_J400000 5 3200 0.5 3000 gauss:400000:14
wait
