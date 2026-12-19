#!/bin/bash
# fetch.sh : pull all run logs/jsonl from both boxes into res/ (tar over ssh)
cd "$(dirname "$0")"; mkdir -p res
for h in cloudml2:/tmp/r410 cloudml3:/public-tools/r410; do
 ssh ${h%%:*} "cd ${h#*:}/runs; tar czf - \$(ls *.log *.jsonl *.args.json *.done 2>/dev/null)" | tar xzf - -C res
done
ls res/*.done | wc -l
