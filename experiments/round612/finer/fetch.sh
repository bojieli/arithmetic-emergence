set -eu
for spec in cloudml:abelian cloudml3:abelian cloudml5:abelian;do
 host=${spec%:*};law=${spec#*:}
 dir=/public-tools/r612/$law
 listing=$(mier-connect ssh "$host" -- "cd $dir && ls *_1000_*_70.npz 2>/dev/null || true")
 for file in $listing;do
  if [ ! -s "$law/$file" ];then scp -O "$host:$dir/$file" "$law/$file.part";mv "$law/$file.part" "$law/$file";fi
 done
done
