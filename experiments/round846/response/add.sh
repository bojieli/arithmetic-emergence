set -eu
export TMPDIR=$PWD
while [ $# -gt 0 ];do
 g=$1;law=$2;mode=$3;fixed=$4;shift 4
 nohup sh worker.sh "$g" "$law" "$mode" "$fixed" "$prior" </dev/null >gpu$g.log 2>&1 &
 echo "$g $! $law $mode $fixed" >>pids
done
cat pids
