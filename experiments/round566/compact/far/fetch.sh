set -eu
mode=$1
case "$mode" in cal) n=6;; blind) n=5;; *) exit 3;;esac
mier-connect ssh cloudml2 "cd /public-tools/r566/far;test \"\$(wc -l <log)\" -ge $n && python3 redact.py $mode" > "$mode.digest"
test "$(wc -c <"$mode.digest")" -eq 65
mier-connect ssh cloudml2 "cd /public-tools/r566/far;cat $mode.npz" >"$mode.npz"
echo "$(cat "$mode.digest")  $mode.npz"|shasum -a 256 -c -
