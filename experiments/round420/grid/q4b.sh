#!/bin/bash
cd /public-tools/grid420
./pair.sh 4 d4well > pr_d4well.txt 2>&1
./pair.sh 4 d3well > pr_d3well.txt 2>&1
./big.sh  4 b4     > bg_b4.txt     2>&1
./form.sh 4 d2p    > fm_d2p.txt    2>&1
./form.sh 4 d4p2   > fm_d4p2.txt   2>&1
echo Q4BDONE
