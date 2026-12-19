set -eu
mkdir -p ../..//round518/breath/r526
for host in cloudml cloudml2 cloudml3;do (
 d=/public-tools/r526
 mier-connect ssh $host -- "cd $d; OPENBLAS_NUM_THREADS=1 python3 reduce.py; ls *.trace.npz 2>/dev/null" >$host.txt
 for f in $(sort -u $host.txt);do scp -O $host:$d/$f ../../round518/breath/r526/;done
) & done;wait
