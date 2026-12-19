set -eu
sh send.sh cloudml4 0 tour pair200 .04 1 tour pair240 .04 2 tour iso .04 3 tour scale200 .04 4 tour scale240 .04 5 tour raw200 .04 6 tour pair200 .08 7 tour pair240 .08 >launch4.log 2>&1 &
sh send.sh cloudml3 0 uniform pair200 .04 1 uniform pair240 .04 2 uniform iso .04 6 uniform scale200 .04 >launch3.log 2>&1 &
sh send.sh cloudml5 1 uniform scale240 .04 2 uniform raw200 .04 3 tour iso .08 >launch5.log 2>&1 &
sh send.sh cloudml2 1 tour scale200 .08 4 tour scale240 .08 7 tour raw200 .08 >launch2.log 2>&1 &
wait
grep '^[0-9]' launch*.log
