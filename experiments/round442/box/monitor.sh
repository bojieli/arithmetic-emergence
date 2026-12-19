#!/bin/sh
set -eu
for attempt in $(seq 1 72); do
    if sh fetch.sh && python3 -c 'import json,sys; rows=list(map(json.loads,open("snapshot.jsonl"))); sys.exit(not(len(rows)==5 and all(r[-1][0]==20000 for a,r in rows)))'; then
        echo "All five traces complete"
        exit 0
    fi
    sleep 300
done
