set -eu
while :;do n=$(mier-connect ssh cloudml2 -- 'cd /tmp/r1123;ls *.bin 2>/dev/null|wc -l');echo "$(date) $n complete";if test "$n" = 2;then bash fetch.sh;break;fi;sleep 45;done
