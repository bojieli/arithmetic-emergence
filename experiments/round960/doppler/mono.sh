set -e
for g in 80 48 2000; do
 sh both.sh 1 .125 "$g" "240 300" mono
done
