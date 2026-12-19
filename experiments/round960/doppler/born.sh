set -e
for g in 80 2000; do
 for mode in mono dip; do
  sh both.sh 1 .125 "$g" 240 "$mode" clean
 done
done
