sh start.sh cloudml3 1 main 80 4 .25 40000 1.15 220 .06 1 &
sh start.sh cloudml3 2 temporal 80 4 .125 40000 1.15 220 .06 1 &
sh start.sh cloudml4 1 wide 100 4 .25 40000 1.15 300 .06 1 &
sh start.sh cloudml4 2 bare 80 4 .25 40000 1.15 220 0 1 &
wait
