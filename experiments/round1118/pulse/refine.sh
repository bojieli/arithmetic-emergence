set -eu
./blank .5 .05 70 50 .001 >blank50fine.dat &
for a in .001 -.001;do
 ./pulse .5 .05 70 50 "$a" >.5_.05_70_50_$a.dat &
done
wait
cp .5_.05_70_600_0.dat .5_.05_70_50_0.dat
