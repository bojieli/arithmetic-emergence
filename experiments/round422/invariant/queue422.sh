#!/bin/bash
# usage: queue422.sh <gpu> <queuefile>
# queuefile lines:  <tag> <args to gpu422.py ...>
cd /tmp/boost398.ebJkscJO || exit 1
gpu=$1; qf=$2
while IFS= read -r line; do
  [ -z "$line" ] && continue
  case "$line" in \#*) continue;; esac
  set -- $line
  tag=$1; shift
  if [ -s "r422_$tag.txt" ] && grep -q "^T" "r422_$tag.txt" && ! pgrep -f "r422_$tag" >/dev/null; then
    :
  fi
  echo "[$(date -u +%H:%M:%S)] queue gpu$gpu start $tag : $*" >> r422_queue_gpu$gpu.log
  PYTHONPATH=lib13 CUDA_VISIBLE_DEVICES=$gpu python3 gpu422.py "$@" \
     > r422_$tag.txt 2> r422_$tag.err
  echo "[$(date -u +%H:%M:%S)] queue gpu$gpu done  $tag rc=$?" >> r422_queue_gpu$gpu.log
done < "$qf"
echo "[$(date -u +%H:%M:%S)] queue gpu$gpu EMPTY" >> r422_queue_gpu$gpu.log
