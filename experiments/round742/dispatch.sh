set -eu
send(){
 (cd "$1";tar cf - volume.cu init.bin lane.sh|mier-connect ssh "$2" -- "mkdir -p /public-tools/r742$1 && cd /public-tools/r742$1 && tar xkf - && ln -s ../r$3/*.map . && sh lane.sh $4")
}
send product cloudml3 728 "1 7280 '' 2 7281 ''" &
send oblique cloudml2 730 "3 7300 ''" &
send oblique cloudml 730 "2 7301 ''" &
wait
