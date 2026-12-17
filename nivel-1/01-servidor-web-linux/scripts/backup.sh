#!/usr/bin/env bash
set -euo pipefail

BASE_DIR="/home/biel/devops/nivel-1/01-servidor-web-linux"
BACKUP_DIR="${BASE_DIR}/backups"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
ARCHIVE="${BACKUP_DIR}/backup_${TIMESTAMP}.tar.gz"

mkdir -p "${BACKUP_DIR}"
tar -czf "${ARCHIVE}" -C "${BASE_DIR}" web nginx

# Mantener solo los backups de los últimos 7 días
find "${BACKUP_DIR}" -name "backup_*.tar.gz" -type f -mtime +7 -delete

echo "[$(date '+%Y-%m-%d %H:%M:%S')] Backup creado: ${ARCHIVE}"
