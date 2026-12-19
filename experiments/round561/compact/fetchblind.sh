set -eu
mier-connect ssh cloudml2 'cd /public-tools/r561;test "$(wc -l <log)" -eq 10 && python3 redact.py' > blind.digest
test "$(wc -c <blind.digest)" -eq 65
mier-connect ssh cloudml2 'cd /public-tools/r561;cat blind.npz' >blind.npz
echo "$(cat blind.digest)  blind.npz" |shasum -a 256 -c -
