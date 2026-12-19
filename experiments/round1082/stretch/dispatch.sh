set -eu
start_stretch(){
 host=$1;shift
 echo "$host"
 COPYFILE_DISABLE=1 tar cf - move.cu init.py reduce.py run.sh worker.sh lane.sh | mier-connect ssh "$host" -- "mkdir /dev/shm/arithmetic-r1082 && ln -s /dev/shm/arithmetic-r1082 /public-tools/r1082 && cd /public-tools/r1082 && tar xkf - && sh lane.sh $*"
}
start_stretch cloudml r1073 0 high l200 .02 1 high m200 .02 2 high p200 .02
start_stretch cloudml3 r969 0 rest l200 .02 2 rest m200 .02 3 rest p200 .02 4 high m200 .01
start_stretch cloudml2 r969 6 rest m200 .01
