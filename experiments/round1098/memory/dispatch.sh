set -eu
COPYFILE_DISABLE=1 tar cf - dense.cu *.bin plan worker.sh | mier-connect ssh cloudml -- 'mkdir /dev/shm/arithmetic-r1098 && cd /dev/shm/arithmetic-r1098 && tar xkf - && sh worker.sh'
