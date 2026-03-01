#!/bin/sh
set -e

if [ -z "$DATABASE_URL" ]; then
  echo "DATABASE_URL is not set"
  exit 1
fi

# Extract host and port from DATABASE_URL (basic parsing)
DB_HOST=$(echo "$DATABASE_URL" | sed -E 's|.*@([^:/]+).*|\1|')
DB_PORT=$(echo "$DATABASE_URL" | sed -E 's|.*:([0-9]+)/.*|\1|')

if [ -z "$DB_PORT" ]; then
  DB_PORT=5432
fi

for i in $(seq 1 30); do
  if nc -z "$DB_HOST" "$DB_PORT"; then
    echo "Database is up"
    exit 0
  fi
  echo "Waiting for database... ($i)"
  sleep 2
done

echo "Database did not become ready in time"
exit 1
