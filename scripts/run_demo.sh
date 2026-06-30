#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${BASE_URL:-http://localhost:8000}"
CHALLENGE_ID=$(curl -sS -X POST "$BASE_URL/challenges" \
  -H 'Content-Type: application/json' \
  -d @examples/challenges/add_numbers.json | python -c 'import json,sys; print(json.load(sys.stdin)["id"])')
SUBMISSION_ID=$(curl -sS -X POST "$BASE_URL/challenges/$CHALLENGE_ID/submissions" \
  -H 'Content-Type: application/json' \
  -d @examples/submissions/mock_good.json | python -c 'import json,sys; print(json.load(sys.stdin)["id"])')

curl -sS -X POST "$BASE_URL/submissions/$SUBMISSION_ID/evaluate" >/dev/null
curl -sS "$BASE_URL/challenges/$CHALLENGE_ID/ranking"
printf '\n'
