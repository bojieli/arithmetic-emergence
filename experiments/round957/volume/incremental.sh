set -eu
for h in cloudml2 cloudml4;do
 mier-connect ssh "$h" -- 'cd /public-tools/r957;ls *_720_2.txt' |tr -d '\r' | while read -r file;do
   f=${file%.txt}
   if ! test -s "$file";then
    mier-connect ssh "$h" -- "cd /public-tools/r957;tar cf - $f.npy $f.vol.npy $file"|tar xf -
   fi
 done
done
