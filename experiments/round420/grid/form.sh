#!/bin/bash
# round420 formation runs: disordered start at fixed charge density rho_J = m<|Psi|^2>, periodic box.
# usage: form.sh <gpu> <part>
cd /public-tools/grid420
g=$1; part=$2
E(){ CUDA_VISIBLE_DEVICES=$g ./grid mode=evolve bc=per init=noise out=10 Rc=30 nb=60 drb=1.0 "$@" ; }
case $part in
d3)  for rho in 1e-4 1e-3 1e-2 5e-2; do
       E d=3 n=256 h=0.5 rho=$rho smooth=320 seed=1 T=3000 cg=8 cgfile=cg_d3_$rho.bin
     done ;;
d3b) for rho in 1e-3 1e-2; do for sd in 2 3; do
       E d=3 n=256 h=0.5 rho=$rho smooth=320 seed=$sd T=3000 cg=8 cgfile=cg_d3_${rho}_s$sd.bin
     done; done
     for rho in 1e-3 1e-2; do
       E d=3 n=256 h=0.5 rho=$rho smooth=2000 seed=1 T=3000 cg=8 cgfile=cg_d3_${rho}_xi10.bin
     done ;;
d3c) # controls: attraction off, background pinned, zero charge
     for rho in 1e-3 1e-2; do
       E d=3 n=256 h=0.5 rho=$rho smooth=320 seed=1 T=3000 noatt=1 cg=8 cgfile=cg_d3_${rho}_noatt.bin
       E d=3 n=256 h=0.5 rho=$rho smooth=320 seed=1 T=3000 pin=1  cg=8 cgfile=cg_d3_${rho}_pin.bin
     done ;;
d3conv) # spacing and box convergence of the same seed
     E d=3 n=512 h=0.25 rho=1e-2 smooth=1280 seed=1 T=1500 cg=16 cgfile=cg_d3_conv_h025.bin
     E d=3 n=128 h=1.0  rho=1e-2 smooth=80   seed=1 T=1500 cg=4  cgfile=cg_d3_conv_h1.bin
     E d=3 n=384 h=0.5  rho=1e-2 smooth=320  seed=1 T=1500 cg=12 cgfile=cg_d3_conv_L192.bin ;;
d4)  for rho in 1e-5 1e-4 1e-3 1e-2; do
       E d=4 n=96 h=1.0 rho=$rho smooth=160 seed=1 T=3000 cg=8 cgfile=cg_d4_$rho.bin
     done ;;
d4b) for rho in 1e-4 1e-3; do for sd in 2 3; do
       E d=4 n=96 h=1.0 rho=$rho smooth=160 seed=$sd T=3000 cg=8 cgfile=cg_d4_${rho}_s$sd.bin
     done; done
     E d=4 n=96 h=1.0 rho=1e-3 smooth=160 seed=1 T=3000 noatt=1 cg=8 cgfile=cg_d4_1e-3_noatt.bin
     E d=4 n=96 h=1.0 rho=1e-3 smooth=160 seed=1 T=3000 pin=1   cg=8 cgfile=cg_d4_1e-3_pin.bin
     E d=4 n=128 h=0.75 rho=1e-3 smooth=284 seed=1 T=1500 cg=8 cgfile=cg_d4_1e-3_h075.bin ;;
d2)  for rho in 1e-4 1e-3 1e-2; do
       E d=2 n=1024 h=0.5 rho=$rho smooth=320 seed=1 T=6000 cg=8 cgfile=cg_d2_$rho.bin
     done
     E d=2 n=1024 h=0.5 rho=1e-3 smooth=320 seed=1 T=6000 noatt=1 cg=8 cgfile=cg_d2_1e-3_noatt.bin
     E d=2 n=1024 h=0.5 rho=1e-3 smooth=320 seed=1 T=6000 pin=1   cg=8 cgfile=cg_d2_1e-3_pin.bin
     E d=2 n=2048 h=0.25 rho=1e-3 smooth=1280 seed=1 T=3000 cg=16 cgfile=cg_d2_1e-3_h025.bin
     E d=2 n=2048 h=0.5 rho=1e-3 smooth=320 seed=1 T=6000 cg=16 cgfile=cg_d2_1e-3_L1024.bin ;;
d0)  # zero charge control: pure Y noise, no psi (rho tiny) in every d
     E d=3 n=256 h=0.5 rho=1e-12 smooth=320 seed=1 T=1000
     E d=4 n=96  h=1.0 rho=1e-12 smooth=160 seed=1 T=1000
     E d=2 n=1024 h=0.5 rho=1e-12 smooth=320 seed=1 T=1000 ;;
d3p) # PRIMARY d=3 formation: background pinned (Jeans swindle; the free run shows the uniform collapse)
     for rho in 1e-4 1e-3 1e-2 5e-2; do
       E d=3 n=256 h=0.5 rho=$rho smooth=320 seed=1 T=4000 pin=1 cg=8 cgfile=cg_d3p_$rho.bin
     done ;;
d3p2) for rho in 1e-3 1e-2; do for sd in 2 3; do
       E d=3 n=256 h=0.5 rho=$rho smooth=320 seed=$sd T=4000 pin=1 cg=8 cgfile=cg_d3p_${rho}_s$sd.bin
     done; done
     for rho in 1e-3 1e-2; do
       E d=3 n=256 h=0.5 rho=$rho smooth=2000 seed=1 T=4000 pin=1 cg=8 cgfile=cg_d3p_${rho}_xi10.bin
       E d=3 n=256 h=0.5 rho=$rho smooth=320 seed=1 T=4000 pin=1 noatt=1 cg=8 cgfile=cg_d3p_${rho}_noatt.bin
     done ;;
d3pconv) E d=3 n=512 h=0.25 rho=1e-2 smooth=1280 seed=1 T=2000 pin=1 cg=16 cgfile=cg_d3p_h025.bin
     E d=3 n=128 h=1.0  rho=1e-2 smooth=80  seed=1 T=2000 pin=1 cg=4  cgfile=cg_d3p_h1.bin
     E d=3 n=384 h=0.5  rho=1e-2 smooth=320 seed=1 T=2000 pin=1 cg=12 cgfile=cg_d3p_L192.bin
     E d=3 n=512 h=0.5  rho=1e-3 smooth=320 seed=1 T=3000 pin=1 cg=16 cgfile=cg_d3p_L256.bin ;;
d4p) for rho in 1e-5 1e-4 1e-3 1e-2; do
       E d=4 n=96 h=1.0 rho=$rho smooth=160 seed=1 T=4000 pin=1 cg=8 cgfile=cg_d4p_$rho.bin
     done ;;
d4p2) for rho in 1e-4 1e-3; do for sd in 2 3; do
       E d=4 n=96 h=1.0 rho=$rho smooth=160 seed=$sd T=4000 pin=1 cg=8 cgfile=cg_d4p_${rho}_s$sd.bin
     done; done
     E d=4 n=96 h=1.0 rho=1e-3 smooth=160 seed=1 T=4000 pin=1 noatt=1 cg=8 cgfile=cg_d4p_1e-3_noatt.bin
     E d=4 n=112 h=0.75 rho=1e-3 smooth=284 seed=1 T=2500 pin=1 cg=8 cgfile=cg_d4p_1e-3_h075.bin
     E d=4 n=84  h=1.0  rho=1e-3 smooth=160 seed=1 T=2500 pin=1 cg=7 cgfile=cg_d4p_1e-3_L84.bin
     E d=4 n=112 h=1.0  rho=1e-3 smooth=160 seed=1 T=2500 pin=1 cg=8 cgfile=cg_d4p_1e-3_L112.bin ;;
d2p) for rho in 1e-4 1e-3 1e-2; do
       E d=2 n=1024 h=0.5 rho=$rho smooth=320 seed=1 T=8000 pin=1 cg=8 cgfile=cg_d2p_$rho.bin
     done
     E d=2 n=1024 h=0.5 rho=1e-3 smooth=320 seed=1 T=8000 pin=1 noatt=1 cg=8 cgfile=cg_d2p_1e-3_noatt.bin
     E d=2 n=2048 h=0.25 rho=1e-3 smooth=1280 seed=1 T=4000 pin=1 cg=16 cgfile=cg_d2p_h025.bin
     E d=2 n=2048 h=0.5 rho=1e-3 smooth=320 seed=1 T=8000 pin=1 cg=16 cgfile=cg_d2p_L1024.bin
     for sd in 2 3; do E d=2 n=1024 h=0.5 rho=1e-3 smooth=320 seed=$sd T=8000 pin=1 cg=8 cgfile=cg_d2p_1e-3_s$sd.bin; done ;;
esac
echo FORMDONE $part
