set -e
sh send.sh cloudml2 120 0 main80 80 4 .25 init &
sh send.sh cloudml3 120 0 random80 80 4 .25 random66514 &
sh send.sh cloudml4 200 0 main160 80 4 .25 init &
sh send.sh cloudml5 200 3 random160 80 4 .25 random66514 &
wait
