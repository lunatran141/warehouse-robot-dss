#!/usr/bin/env bash
set -euo pipefail

EXPERIMENT="${1:-smoke-test}"
THREADS="${2:-1}"

mkdir -p experiments/results

run_experiment() {
  local exp_name="$1"
  local exp_threads="$2"
  local out_file="/workspace/experiments/results/${exp_name}.csv"

  docker compose run --rm -T netlogo \
    /opt/netlogo/netlogo-headless.sh \
    --model /workspace/model/WarehouseRobot.nlogox \
    --setup-file /workspace/experiments/experiments.xml \
    --experiment "${exp_name}" \
    --table "${out_file}" \
    --threads "${exp_threads}"

  echo "Completed: ${exp_name} -> experiments/results/${exp_name}.csv"
}

if [ "${EXPERIMENT}" = "all-t11" ]; then
  run_experiment "t11-strategy-benchmark" "${THREADS}"
  run_experiment "t11-dss-goal-matrix" "${THREADS}"
else
  run_experiment "${EXPERIMENT}" "${THREADS}"
fi
