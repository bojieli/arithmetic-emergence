for om in 33 37;do
 ./evol mass $om .05 5e-7 > half$om.txt &
 ./evol mass $om .025 1e-6 > step$om.txt &
done
wait
