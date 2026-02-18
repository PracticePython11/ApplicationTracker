#!/bin/bash
# Helper script to run migrations in Docker container

set -e

CONTAINER_NAME="job_tracker_backend"

# Check if container is running
if ! docker ps | grep -q $CONTAINER_NAME; then
    echo "Error: Backend container is not running."
    echo "Please start the containers first with: docker-compose up -d"
    exit 1
fi

# Run migration command in container
if [ "$1" = "generate" ]; then
    echo "Generating new migration..."
    docker exec $CONTAINER_NAME alembic revision --autogenerate -m "${2:-Auto-generated migration}"
elif [ "$1" = "upgrade" ]; then
    echo "Upgrading database..."
    docker exec $CONTAINER_NAME alembic upgrade head
elif [ "$1" = "downgrade" ]; then
    echo "Downgrading database..."
    docker exec $CONTAINER_NAME alembic downgrade -1
elif [ "$1" = "history" ]; then
    echo "Migration history:"
    docker exec $CONTAINER_NAME alembic history
else
    echo "Usage: ./scripts/migrate.sh [generate|upgrade|downgrade|history] [message]"
    echo ""
    echo "Commands:"
    echo "  generate [message] - Generate a new migration"
    echo "  upgrade            - Apply all pending migrations"
    echo "  downgrade          - Rollback last migration"
    echo "  history            - Show migration history"
    echo ""
    echo "Examples:"
    echo "  ./scripts/migrate.sh generate 'Initial migration'"
    echo "  ./scripts/migrate.sh upgrade"
    exit 1
fi

echo "Done!"
