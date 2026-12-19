#!/bin/bash
set -euo pipefail
gpu=$1
date
hostname
df -h /dev/shm
free -h
nvidia-smi -i "$gpu" --query-gpu=index,name,memory.used,memory.free,utilization.gpu --format=csv
check(){ nvidia-smi -i "$gpu" --query-gpu="$1" --format=csv,noheader,nounits; }
test "$(check memory.used)" -lt 50
test "$(check utilization.gpu)" -eq 0
test "$(check memory.free)" -gt 30000
test "$(df -Pk /dev/shm |awk 'END{print $4}')" -gt 5000000
test "$(awk '/MemAvailable:/{print $2}' /proc/meminfo)" -gt 10000000
