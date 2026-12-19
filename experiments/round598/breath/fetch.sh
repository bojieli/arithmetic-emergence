set -eu
for host in cloudml3 cloudml4 cloudml5;do
 dir=/public-tools/r598
 listing=$(mier-connect ssh "$host" -- "cd $dir && ls *_2100_*_70.npz 2>/dev/null || true")
 for file in $listing;do
  if [ ! -s "$file" ];then scp -O "$host:$dir/$file" "$file.part";mv "$file.part" "$file";fi
 done
done
