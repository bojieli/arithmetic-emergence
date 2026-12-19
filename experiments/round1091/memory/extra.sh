set -eu
for k in 0 1 2 3;do
 awk '$1=="peak"||$1=="linear"||$1=="narrow"||$1=="rms" {$6=3200;print}' plan$k >large$k
done
sha256sum extension.md extra.sh large? >extended.sha256
COPYFILE_DISABLE=1 tar cf - large? | mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1091 && tar xkf - && mkdir extra && cd extra && ln -s ../evolve ../inputs.bin ../worker.sh . && for k in 0 1 2 3;do ln -s ../large$k plan$k; done; sh worker.sh'
