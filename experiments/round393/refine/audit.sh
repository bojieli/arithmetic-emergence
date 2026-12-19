set -eu
cd "$(dirname "$0")"
d=$(ssh cloudml 'mktemp -d /tmp/audit393.XXXXXXXX')
for i in 1 2;do
 c=$(cat host$i)
 ssh cloudml2 "cd $c;tar cf - sym$i.cu profile$i.bin refine.cu h*.dat h*.json" |ssh cloudml "mkdir $d/s$i;cd $d/s$i;tar xf -"
 src=../../round372/canonical
 if [ "$i" = 2 ];then src=../../round373/species;fi
 ssh cloudml "cd $d/s$i;cat >canonical.cu;diff -U0 canonical.cu sym$i.cu || test \$? -eq 1;diff -U0 sym$i.cu refine.cu || test \$? -eq 1" <"$src/vary.cu" >"audit$i.diff"
done
ssh cloudml "cd $d;OPENBLAS_NUM_THREADS=1 python3 - $(cat ../../round386/box/host1) $(cat ../../round386/box/host2)" <audit.py >audit.txt
cat audit.txt
ssh cloudml "cd $d;OPENBLAS_NUM_THREADS=1 python3 -" <vacuum.py >vacuum.txt
ssh cloudml "cd $d;OPENBLAS_NUM_THREADS=1 python3 - s1 s2" <physical.py >audit_rates.txt
