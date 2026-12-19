#!/bin/bash
# round420: the low-density d=3 formation runs.  At rho_J=1e-3 a Jeans mass is J~1300, whose stationary
# energy is only half of m*J, so forming it means radiating away half its rest energy, which a closed
# periodic box cannot do.  At rho_J<=1e-4 a Jeans mass is J~60, binding ~6%, which the box can absorb.
cd /public-tools/grid420
g=$1
F(){ CUDA_VISIBLE_DEVICES=$g ./gridf mode=evolve bc=per init=noise pin=1 out=25 Rc=25 nb=80 drb=1.0 "$@" ; }
F d=3 n=512 h=1.0 rho=1e-4 smooth=1280 seed=1 T=8000 cg=16 cgfile=cgl_d3_1e-4.bin
F d=3 n=512 h=1.0 rho=3e-5 smooth=2880 seed=1 T=12000 cg=16 cgfile=cgl_d3_3e-5.bin
F d=3 n=512 h=1.0 rho=1e-4 smooth=1280 seed=2 T=8000 cg=16 cgfile=cgl_d3_1e-4_s2.bin
F d=3 n=512 h=1.0 rho=1e-4 smooth=1280 seed=1 T=8000 noatt=1 cg=16 cgfile=cgl_d3_1e-4_noatt.bin
F d=3 n=512 h=1.0 rho=0    smooth=1280 seed=1 T=4000 cg=16 cgfile=cgl_d3_zero.bin
F d=3 n=256 h=1.0 rho=1e-4 smooth=1280 seed=1 T=8000 cg=8 cgfile=cgl_d3_1e-4_L256.bin
F d=3 n=512 h=0.5 rho=1e-4 smooth=320 seed=1 T=4000 cg=16 cgfile=cgl_d3_1e-4_h05.bin
F d=4 n=112 h=1.5 rho=3e-5 smooth=569 seed=1 T=8000 cg=14 cgfile=cgl_d4_3e-5.bin
F d=2 n=1024 h=1.0 rho=1e-4 smooth=1280 seed=1 T=20000 cg=16 cgfile=cgl_d2_1e-4.bin
echo LOWDONE
