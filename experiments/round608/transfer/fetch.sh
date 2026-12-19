set -eu
for spec in cloudml:native cloudml:abelian cloudml2:native cloudml3:native cloudml3:abelian cloudml5:abelian;do
 host=${spec%:*};law=${spec#*:}
 dir=/public-tools/r608/$law
 listing=$(mier-connect ssh "$host" -- "cd $dir && ls *_1000_*_70.npz 2>/dev/null || true")
 for file in $listing;do
  if [ ! -s "$law/$file" ];then scp -O "$host:$dir/$file" "$law/$file.part";mv "$law/$file.part" "$law/$file";fi
 done
done
