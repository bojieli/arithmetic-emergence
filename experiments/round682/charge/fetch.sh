set -eu
for f in main bare;do
 mier-connect ssh cloudml2 -- "cd /public-tools/r682 && head -n \$(wc -l <$f.txt) $f.txt" >$f.tmp
 if [ "$(wc -l <$f.tmp)" -gt 0 ];then mv "$f.tmp" "$f.txt";fi
done
