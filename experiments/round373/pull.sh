set -eu
for pair in pair:90RHNHq4 pairbudget:60Bjx4In pairsecond:t967K02S; do
 (cd ${pair%:*}; ssh cloudml2 "cd /tmp/inertia371.${pair#*:}; tar czf - vary.cu \$(for f in *.json;do echo \$f \${f%.json}.dat;done)" |tar xzf -; bash check.sh |grep -E ' 5 |^exponent 5|^budget')
done
