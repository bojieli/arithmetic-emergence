set -eu
tar cf - fineworker.sh |mier-connect ssh cloudml4 -- 'cd /public-tools/r818 && tar xkf - && while read g old law mode; do
 if ! kill -0 "$old" 2>/dev/null && test ! -f "${law}_${mode}_.02_0_240.txt" && test ! -e "${law}_${mode}_.02_0_240.tmp";then
 test "$(wc -l <"${law}_${mode}_.5_0_4.txt")" -eq 5 || exit 1
 nohup sh fineworker.sh "$g" "$law" "$mode" .02 </dev/null >resumed$g.log 2>&1 & echo "$g $! $law $mode" >>resumed
 fi
done <finepids;cat resumed'
