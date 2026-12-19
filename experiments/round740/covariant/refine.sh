set -eu
k=$1
sh cpu.sh "$k" .08 .008 "$k"
for h in .08 .04;do
 tag="r${h}_$k"
 ./make "$k" "$h" .004 "$tag"
 sh cpu.sh "$k" "$h" .004 "$tag"
done
