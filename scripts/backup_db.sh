#!/usr/bin/env bash
# ──────────────────────────────────────────────────
# backup_db.sh — Dump the Odoo PostgreSQL database
# ──────────────────────────────────────────────────
# Usage:  ./scripts/backup_db.sh [database_name]
# Output: backups/<db_name>_<timestamp>.sql.gz

set -euo pipefail

DB_NAME="${1:-odoo_db}"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="backups/${DB_NAME}_${TIMESTAMP}.sql.gz"

echo "🗄️  Backing up database '${DB_NAME}' ..."
docker compose exec -T db pg_dump -U odoo "${DB_NAME}" | gzip > "${BACKUP_FILE}"
echo "✅  Backup saved to ${BACKUP_FILE}"
