set -eu
for spec in cloudml4:1.02:r578 cloudml5:0.98:r578 cloudml:0.99:r578 cloudml2:1.01:r578 cloudml3:0.99:r578 cloudml4:1.01:r578kick;do
 host=${spec%%:*};f=${spec#*:};c=${f%:*};dir=/public-tools/${f#*:}
 listing=$(mier-connect ssh "$host" -- "cd $dir 2>/dev/null && ls *_2100_*_70.npz 2>/dev/null || true")
 for file in $listing;do
  if [ ! -s "$c/$file" ];then scp -O "$host:$dir/$file" "$c/$file.part";mv "$c/$file.part" "$c/$file";fi
 done
done
