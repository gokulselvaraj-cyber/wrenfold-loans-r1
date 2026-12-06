#!/usr/bin/env bash
set -euo pipefail
IMAGE="registry.example.com/wrenfold/loans:${1:-latest}"
echo "deploying ${IMAGE}"
docker pull "${IMAGE}"
docker run -d --name loans -p 8080:8080 "${IMAGE}"
