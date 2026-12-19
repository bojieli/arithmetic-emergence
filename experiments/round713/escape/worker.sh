set -eu
tag=$1
case "$tag" in
  npair2400|nsel2400) on=2400;;
  npair3200|nsel3200) on=3200;;
  *) exit 7;;
esac
while :;do
 used=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=memory.used --format=csv,noheader,nounits) && [ "$used" -lt 50 ] && break
 sleep 10
done
./radial "$on" 500 <"$tag.bin" >"$tag.smoke"
awk -f check.awk "$tag.check" "$tag.smoke"
echo "pilot passed" >&2
exec ./radial "$on" 1300000 <"$tag.bin"
