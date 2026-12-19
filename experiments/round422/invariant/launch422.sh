#!/bin/bash
# $1 gpu  $2 tag  $3.. args to gpu422.py
cd /tmp/boost398.ebJkscJO || exit 1
gpu=$1; tag=$2; shift 2
nohup env PYTHONPATH=lib13 CUDA_VISIBLE_DEVICES=$gpu python3 gpu422.py "$@" \
  > /tmp/boost398.ebJkscJO/r422_$tag.txt 2> /tmp/boost398.ebJkscJO/r422_$tag.err < /dev/null &
echo "launched $tag on gpu $gpu pid $!"
