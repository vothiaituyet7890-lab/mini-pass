#!/bin/bash
TIMESTAMP=$(date +'%Y%m%d_%H%M%S')
mkdir -p /app/backups
mysqldump -h $DATABASE_HOST -u $DATABASE_USER -p$DATABASE_PASSWORD $DATABASE_NAME > /app/backups/db_backup_${TIMESTAMP}.sql
echo "Backup saved /app/backups/db_backup_${TIMESTAMP}.sql"
