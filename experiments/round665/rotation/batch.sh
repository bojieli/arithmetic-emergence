set -eu
host=$1;start=$2;shift 2
args=''
for i;do
 args="$args $i random665$(printf '%02d' $start) .05 1e-05"
 start=$((start+1))
done
sh send.sh "$host" $args
