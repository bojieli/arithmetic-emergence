set -eu
while :;do
 complete=$(mier-connect ssh cloudml2 -- 'cd /tmp/r1114;ls *.bin 2>/dev/null|wc -l')
 echo "$(date) $complete complete"
 if [ "$complete" -ge "$1" ]; then bash fetch.sh;break; fi
 sleep 45
done
