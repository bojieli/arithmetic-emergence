set -eu
cd "$(dirname "$0")"
for q in W M P 414;do
../../round417/relational/.venv/bin/python -u profile_test.py "$q" > "$q.log" &
done
wait
