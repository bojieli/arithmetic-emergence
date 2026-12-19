set -eu
export CUDA_VISIBLE_DEVICES=$1
for tag in "$2" "$3";do
 for version in 0 1;do
  law=seed$tag$version
  for m in 0 .50;do
   bash run.sh "$law" "$m" .5 .125 0 4
   bash run.sh "$law" "$m" .04 .02 0 240
  done
 done
done
echo DONE
