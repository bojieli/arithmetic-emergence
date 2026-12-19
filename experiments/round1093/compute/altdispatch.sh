set -eu
COPYFILE_DISABLE=1 tar cf - altlane.sh alternate.md altworker.py runner.py xor.cu alt.npz alt.sha256 |mier-connect ssh cloudml2 -- 'mkdir /dev/shm/arithmetic-r1093alt && cd /dev/shm/arithmetic-r1093alt && tar xkf - && sh altlane.sh'
