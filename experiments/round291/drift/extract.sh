set -e
for i in 0 1 2 3 4 5; do
  head -12 "../../round290/late/raw$i.txt"
  tail -12 "../../round290/late/raw$i.txt"
done > endpoints.txt
