set -eu
cd /public-tools/r665
while [ $# -gt 0 ]; do
 g=$1;shift
 (
 export CUDA_VISIBLE_DEVICES=$g
 for k in "$@";do
   f=random665${k}_1e-05
   test ! -e "${f}_.05.txt"
   while [ "$(nvidia-smi -i "$g" --query-gpu=memory.used --format=csv,noheader,nounits)" -gt 49 ]; do sleep 10;done
   ./radial 1 .05 10000000 <"$f.bin" >"${f}_.05.txt" 2>"gpu$g-$k.log"
 done
 ) 
 break
done
