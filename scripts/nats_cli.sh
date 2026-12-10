#!/usr/bin/env bash
set -euo pipefail
 
NATS_CONTAINER_ID="$(docker compose ps -q nats)"
 
if [ -z "$NATS_CONTAINER_ID" ]; then
  echo "NATS container is not running. Run: make up"
  exit 1
fi
 
NATS_NETWORK="$(docker inspect "$NATS_CONTAINER_ID" --format '{{range $name, $_ := .NetworkSettings.Networks}}{{println $name}}{{end}}' | head -n 1)"
 
docker run --rm \
  --network "$NATS_NETWORK" \
  -v "$PWD:/work" \
  -w /work \
  natsio/nats-box:0.19.3-nonroot \
  nats -s nats://nats:4222 "$@"
