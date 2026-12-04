#!/usr/bin/env bash
# Експеримент ЛР 2: кожен запит у режимах oneshot, rag і agent. Вивід -- у experiment/raw/.
set -u
cd "$(dirname "$0")/.."
export PYTHONUNBUFFERED=1
while IFS=$'\t' read -r type query; do
  echo "== $type: $query"
  for mode in oneshot rag agent; do
    uv run python main.py "$query" --mode "$mode" > "experiment/raw/${type}_${mode}.txt" 2>&1
    sleep 12
  done
done < experiment/queries.tsv
