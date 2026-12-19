set -eu
cd "$(dirname "$0")"
r=$1
if [ "$r" = 0 ];then
 h=cloudml2;gpu=1;src=$(cat ../../round384/match/host);prep="cp $src/s1/restore.cu base1.cu;cp $src/s2/restore.cu base2.cu;cp $src/s1/profile20.bin profile1.bin;cp $src/s2/profile20.bin profile2.bin"
else
 h=cloudml;gpu=$((r-1));src=$(cat ../../round379/relax/host$r);prep="cp $src/vary.cu base$r.cu;cp $src/profile20.bin profile$r.bin"
fi
d=$(ssh "$h" 'mktemp -d /tmp/box386.XXXXXXXX');echo "$d" >host$r
COPYFILE_DISABLE=1 tar cf - launch.py protocol.md run | ssh "$h" "set -e;cd $d;tar xf - 2>/dev/null;$prep;test \$(nvidia-smi -i $gpu --query-gpu=memory.used --format=csv,noheader,nounits) -lt 10;export CUDA_VISIBLE_DEVICES=$gpu OPENBLAS_NUM_THREADS=1 END=\$((\$(date +%s)+43200));nohup bash -e run $r >log 2>&1 </dev/null &"
