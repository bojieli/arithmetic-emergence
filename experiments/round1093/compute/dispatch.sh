set -eu
send_xor(){
 host=$1;shift
 COPYFILE_DISABLE=1 tar cf - protocol.md worker.py runner.py xor.cu media.npz lane.sh freeze.sha256 |mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1093 && cd /dev/shm/arithmetic-r1093 && tar xkf - && sh lane.sh $*"
}
send_xor cloudml3 1 0 4 1 5 2 6 3 7 4
send_xor cloudml2 6 5
