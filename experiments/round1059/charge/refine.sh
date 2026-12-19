set -eu
cd "$(dirname "$0")"
for q in W M P 414;do
../../round417/relational/.venv/bin/python -u fine.py "$q" > "$q.fine" &
done
wait
for q in W M P 414;do
../../round417/relational/.venv/bin/python -c "from direct import run; run('$q',.5,.0625,True)" > "$q.cut" &
done
wait
