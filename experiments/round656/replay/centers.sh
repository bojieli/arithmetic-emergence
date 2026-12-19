set -eu
queue(){
 host=$1;gpu=$2;shift 2
 root=/public-tools/r656
 mier-connect ssh "$host" -- "mkdir $root && df -h $root"
 mkdir -p "$host"
 for r in 642 644;do
  cp ../../round$r/centers/run.cu "$host/r$r.cu"
 done
 while [ $# -gt 0 ];do
  r=$1;h=$2;dt=$3;seed=$4;shift 4
  folder=round623/native;T=1200000
  if [ "$r" = 644 ];then folder=round629/boundary;T=1400000;fi
  if [ "$h" = .5 ];then folder=round630/native;fi
  cp "../../$folder/mixed_$seed.bin" "$host/i${r}_$seed.bin"
  echo "$r $h $dt $seed $T" >>"$host/plan"
 done
 scp -O "$host/"* queue.sh "$host:$root/"
 mier-connect ssh "$host" -- "cd $root; nohup sh queue.sh $gpu >run.log 2>&1 </dev/null & echo \$!"
}
queue cloudml 1 642 1 .05 1e-05 642 1 .05 0 644 1 .05 1e-05 &
queue cloudml3 4 642 .5 .05 1e-05 644 1 .05 0 &
queue cloudml4 0 642 1 .1 0 644 1 .1 1e-05 &
wait
