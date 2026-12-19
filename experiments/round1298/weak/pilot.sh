mier-connect ssh cloudml4 -- "cd /dev/shm/ae1293 && echo $(base64 <pilot.py|tr -d '\n') | base64 -d | OPENBLAS_NUM_THREADS=1 python3"
