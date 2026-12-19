set -eu
for g in 3 4 5 6;do
 case $g in 3|4) law=walk2;; 5|6) law=walk3;;esac
 case $g in 3|5) mode=0;;4|6) mode=.50;;esac
 (while ! grep -q DONE gpu$g.log;do sleep 10;done
  sh fineworker.sh "$g" "$law" "$mode" .02) >fine$g.log 2>&1 &
 echo "$g $! $law $mode" >>finepids
done
wait
