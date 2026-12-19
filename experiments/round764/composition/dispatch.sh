set -eu
shasum -a 256 -c frozen.sha256
sh send.sh cloudml4 0 tour mw200 .04 1 tour mw240 .04 2 tour m200 .04 3 tour m240 .04 4 tour w200 .04 5 tour w240 .04 >launch4.log 2>&1 &
sh send.sh cloudml 0 uniform mw200 .04 1 uniform mw240 .04 2 uniform m200 .04 3 uniform m240 .04 >launch1.log 2>&1 &
sh send.sh cloudml5 0 uniform w200 .04 1 uniform w240 .04 2 tour mw200 .08 3 tour mw240 .08 >launch5.log 2>&1 &
sh send.sh cloudml2 2 tour m200 .08 3 tour m240 .08 5 tour w200 .08 6 tour w240 .08 >launch2.log 2>&1 &
wait
grep '^[0-9]' launch*.log
