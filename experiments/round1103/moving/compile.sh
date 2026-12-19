set -euo pipefail
cd "$(dirname "$0")"
COPYFILE_DISABLE=1 tar cf - five.cu | mier-connect ssh cloudml2 -- 'set -eu; mkdir /tmp/r1103; cd /tmp/r1103; tar xf -; /usr/local/cuda/bin/nvcc -arch=sm_90 -std=c++17 -Xptxas=-v -O3 five.cu -o five; df -h /tmp; python3 -c "import numpy;print(numpy.__version__)"'
