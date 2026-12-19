#!/bin/bash
# Wait for this card's current queue to drain, then run the leave-behind queue, then loop the
# long formation queue so the card is never idle.
cd /public-tools/grid420
g=$1; w=$2
while pgrep -f "$w" > /dev/null; do sleep 300; done
./queue.sh $g > queue_$g.log 2>&1
for k in 1 2 3; do ./big.sh $g b3x > bg_b3x_${g}_${k}.txt 2>&1; ./low.sh $g > bg_low_${g}_${k}.txt 2>&1; done
echo CHAINDONE $g
