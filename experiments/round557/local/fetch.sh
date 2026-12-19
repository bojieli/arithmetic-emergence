set -eu
for spec in cloudml4:1.02 cloudml4:0.98 cloudml5:0.98 cloudml3:1.00;do
 host=${spec%:*};c=${spec#*:};dir=/public-tools/r557/$c
 listing=$(mier-connect ssh "$host" -- "cd $dir && ls *_2100_*_70.npz 2>/dev/null || true")
 for file in $listing;do
  if [ ! -s "$c/$file" ];then scp -O "$host:$dir/$file" "$c/$file.part";mv "$c/$file.part" "$c/$file";fi
 done
done
