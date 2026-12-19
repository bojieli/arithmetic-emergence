set -eu
COPYFILE_DISABLE=1 tar cf - paths.npz move.cu init.py single.py reduce.py run.sh worker.sh lane.sh |mier-connect ssh cloudml -- 'mkdir /dev/shm/arithmetic-r1073 && ln -s /dev/shm/arithmetic-r1073 /public-tools/r1073 && cd /public-tools/r1073 && tar xkf -'
COPYFILE_DISABLE=1 tar chf - -C "$PWD/../../round494/moving" pure.npz weak.npz mixed.npz -C "$PWD/../../round741/boost" 2_2.bin |mier-connect ssh cloudml -- 'cd /public-tools/r1073 && tar xkf - && sha256sum *.npz 2_2.bin && sh lane.sh'
