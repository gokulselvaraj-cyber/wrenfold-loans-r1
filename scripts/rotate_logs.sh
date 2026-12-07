#!/usr/bin/env bash
set -euo pipefail
LOG_DIR="/var/log/wrenfold"
find "$LOG_DIR" -name '*.log' -mtime +30 -delete
echo "rotated logs in $LOG_DIR"
