set -eu
for host in cloudml cloudml2 cloudml3; do
 dir=/public-tools/r546
 listing=$(mier-connect ssh "$host" -- "cd $dir && ls *_2500_*_70.npz 2>/dev/null || true")
 for file in $listing;do
  if [ ! -s "$file" ];then scp -O "$host:$dir/$file" "$file.part";mv "$file.part" "$file";fi
 done
done
