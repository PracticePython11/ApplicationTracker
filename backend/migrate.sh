#!/bin/bash
# Database migration script

set -e

echo "Running database migrations..."

# Generate migration if needed
if [ "$1" = "generate" ]; then
    echo "Generating new migration..."
    alembic revision --autogenerate -m "${2:-Auto-generated migration}"
elif [ "$1" = "upgrade" ]; then
    echo "Upgrading database..."
    alembic upgrade head
elif [ "$1" = "downgrade" ]; then
    echo "Downgrading database..."
    alembic downgrade -1
elif [ "$1" = "history" ]; then
    echo "Migration history:"
    alembic history
else
    echo "Usage: ./migrate.sh [generate|upgrade|downgrade|history] [message]"
    echo "  generate [message] - Generate a new migration"
    echo "  upgrade            - Apply all pending migrations"
    echo "  downgrade          - Rollback last migration"
    echo "  history            - Show migration history"
    exit 1
fi

echo "Migration complete!"
