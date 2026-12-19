set -eu
for host in cloudml4 cloudml5 cloudml; do
 dir=/public-tools/r553
 listing=$(mier-connect ssh "$host" -- "cd $dir && ls *_2800_*_70.npz 2>/dev/null || true")
 for file in $listing;do
  if [ ! -s "$file" ];then scp -O "$host:$dir/$file" "$file.part";mv "$file.part" "$file";fi
 done
done
