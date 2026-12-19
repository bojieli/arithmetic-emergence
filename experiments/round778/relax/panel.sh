set -eu
task(){
 ./radial 1 "$2" "$3" 800 "$4" "$5.bin" 400 "$6" >"$1.raw" 2>"$1.snap"
}
(task zero .05 20000 2 Z 0;task common .05 20000 0 Z 0;task lin .1 5000 2 Z 1)&
(task weak .05 20000 2 W 0;task coarse .1 20000 2 Z 0;task archive .05 20000 0 W 0)&
wait
