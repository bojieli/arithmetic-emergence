#!/bin/bash
set -eu
export OPENBLAS_NUM_THREADS=1
NVCC=${NVCC:-/usr/local/cuda/bin/nvcc}
ARCH=${ARCH:-sm_90}
python3 extended.py
python3 channels.py
python3 dressed.py >carrier.log
python3 chirp.py
python3 selectgen.py >selectgen.log
compile() { "$NVCC" -O3 -arch="$ARCH" "$@"; }
compile original.cu -o sim
compile canon.cu -o canon
compile canon.cu -DFP64 -o canon64
compile channel.cu -o channel
compile channel.cu -DFP64 -o channel64
compile dressed.cu -o dressed
compile dressed.cu -DLOCAL -o local
compile chirp.cu -o chirp
compile selective.cu -o selective
compile combined.cu -o combined
compile preliminary.cu -o preliminary
