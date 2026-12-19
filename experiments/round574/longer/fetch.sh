set -eu
for host in cloudml4 cloudml5;do
 case "$host" in cloudml4) c=1.02;; *) c=1.02;; esac; mkdir -p "$c"
 dir=/public-tools/r574
 listing=$(mier-connect ssh "$host" -- "cd $dir && ls *_2500_*_70.npz 2>/dev/null || true")
 for file in $listing;do
  if [ ! -s "$c/$file" ];then scp -O "$host:$dir/$file" "$c/$file.part";mv "$c/$file.part" "$c/$file";fi
 done
done
