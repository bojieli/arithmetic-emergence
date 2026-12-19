#!/bin/bash
set -eu
for study in coast early;do
 case "$study" in
   coast) ids="d2L60 d4L50 d6L36"; target=30 ;;
   early) ids="d2L40 d4L40 d2L60 d4L50 d6L36"; target=12 ;;
 esac
 for id in $ids;do
    while [ "$(find "$study" -maxdepth 1 -name "$id*.txt" |wc -l)" -lt "$target" ]; do
      if [ "$(date -u +%H%M)" -ge 0624 ];then exit;fi
      sleep 40
    done
    echo "upload $study $id $(date -u)"
    bash relay.sh upload "$study" "$id"
    echo "analyze $study $id $(date -u)"
    bash relay.sh "$study"
    echo "done $study $id $(date -u)"
 done
done
