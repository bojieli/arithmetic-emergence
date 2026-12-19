set -eu
for host in cloudml4 cloudml5 cloudml cloudml3;do
 case "$host" in cloudml4|cloudml) c=1.02;; *) c=0.98;; esac; mkdir -p "$c"
 dir=/public-tools/r569
 listing=$(mier-connect ssh "$host" -- "cd $dir && ls *_2100_*_70.npz 2>/dev/null || true")
 for file in $listing;do
  if [ ! -s "$c/$file" ];then scp -O "$host:$dir/$file" "$c/$file.part";mv "$c/$file.part" "$c/$file";fi
 done
done
