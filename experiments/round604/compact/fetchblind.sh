set -eu
mier-connect ssh cloudml4 'cd /public-tools/r604;test "$(wc -l <log)" -eq 20 && python3 redact.py' > blind.digest
test "$(wc -c <blind.digest)" -eq 65
mier-connect ssh cloudml4 'cd /public-tools/r604;cat blind.npz' >blind.npz
echo "$(cat blind.digest)  blind.npz" | shasum -a 256 -c -
