#!/bin/bash
cd /public-tools/grid420
./pair.sh 3 head    > pr_head.txt    2>&1
./pert.sh 3 in      > pt_in.txt      2>&1
./pert.sh 3 out     > pt_out.txt     2>&1
./pair.sh 3 head2   > pr_head2.txt   2>&1
./pair.sh 3 orbit   > pr_orbit.txt   2>&1
./pert.sh 3 amp     > pt_amp.txt     2>&1
./pert.sh 3 long    > pt_long.txt    2>&1
./form.sh 3 d3p2    > fm_d3p2.txt    2>&1
./form.sh 3 d0      > fm_d0.txt      2>&1
./form.sh 3 d3c     > fm_d3c.txt     2>&1
./big.sh  3 valf    > bg_valf.txt    2>&1
./form.sh 3 d3pconv > fm_d3pconv.txt 2>&1
./pair.sh 3 d4pair  > pr_d4pair.txt  2>&1
./form.sh 3 d3b     > fm_d3b.txt     2>&1
echo Q3BDONE
