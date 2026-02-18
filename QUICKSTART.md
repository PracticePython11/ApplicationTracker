# Quick Start Guide

Get the Job Application Tracker running in minutes.

## Prerequisites

- Docker and Docker Compose
- Git

## Security Setup

Before starting, create your `.env` file with secure credentials:

```bash
# Copy the example file
cp .env.example .env

# Edit .env and change these values:
# - POSTGRES_PASSWORD: Use a strong password
# - SECRET_KEY: Generate a random secret key
```

Generate a secure secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

**Important:** Never commit the `.env` file to git!

## Setup Steps

### 1. Start the Application

```bash
cd application_tracker

# Start all services
docker-compose up -d
```

This starts:
- PostgreSQL database (port 5432)
- Flask backend API (port 8000)
- Angular frontend (port 4200)

### 2. Run Database Migrations

```bash
# Apply migrations to create tables
docker exec job_tracker_backend alembic upgrade head
```

### 3. Verify Services

```bash
# Check all containers are running
docker-compose ps

# Test backend health
curl http://localhost:8000/health
```

### 4. Access the Application

- **Frontend**: http://localhost:4200
- **Backend API**: http://localhost:8000

## Using the Application

### Workflow

1. **Add Companies** → 2. **Add Job Postings** → 3. **Create Applications**

### Example API Usage

#### 1. Create a User

```bash
curl -X POST http://localhost:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe"}'
```

Response:
```json
{
  "id": 1,
  "name": "John Doe"
}
```

#### 2. Create a Company

```bash
curl -X POST http://localhost:8000/api/companies \
  -H "Content-Type: application/json" \
  -d '{"company_name": "Tech Corp"}'
```

Response:
```json
{
  "id": 1,
  "company_name": "Tech Corp"
}
```

#### 3. Create a Job Posting

```bash
curl -X POST http://localhost:8000/api/job-details \
  -H "Content-Type: application/json" \
  -d '{
    "company_id": 1,
    "requisition_id": "REQ-2024-001",
    "position": "Senior Software Engineer",
    "description": "Full-stack development role",
    "salary_range": "$120k-$160k"
  }'
```

Response:
```json
{
  "id": 1,
  "company_id": 1,
  "requisition_id": "REQ-2024-001",
  "position": "Senior Software Engineer",
  "description": "Full-stack development role",
  "salary_range": "$120k-$160k",
  "company": {
    "id": 1,
    "company_name": "Tech Corp"
  }
}
```

#### 4. Create an Application

```bash
curl -X POST http://localhost:8000/api/applications \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "job_id": 1,
    "apply_date": "2024-02-11",
    "salary_requested": 140000,
    "referral": "Jane Smith",
    "status": "Applied"
  }'
```

Response:
```json
{
  "id": 1,
  "user_id": 1,
  "job_id": 1,
  "apply_date": "2024-02-11",
  "salary_requested": 140000.0,
  "referral": "Jane Smith",
  "status": "Applied",
  "user": {
    "id": 1,
    "name": "John Doe"
  },
  "job_details": {
    "id": 1,
    "requisition_id": "REQ-2024-001",
    "position": "Senior Software Engineer",
    "company": {
      "id": 1,
      "company_name": "Tech Corp"
    }
  }
}
```

#### 5. List Applications

```bash
# Get all applications
curl http://localhost:8000/api/applications

# Filter by status
curl "http://localhost:8000/api/applications?status=Applied"

# Filter by user
curl "http://localhost:8000/api/applications?user_id=1"
```

#### 6. Update Application Status

```bash
curl -X PUT http://localhost:8000/api/applications/1 \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "job_id": 1,
    "status": "In Progress"
  }'
```

## Common Commands

### View Logs

```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend
```

### Restart Services

```bash
# Restart all
docker-compose restart

# Restart backend only
docker-compose restart backend
```

### Stop Services

```bash
# Stop all
docker-compose down

# Stop and remove data (WARNING: deletes database)
docker-compose down -v
```

### Database Access

```bash
# Connect to PostgreSQL
docker exec -it job_tracker_db psql -U jobtracker -d job_tracker

# Inside psql:
\dt                          # List tables
\d applications              # Describe table
SELECT * FROM applications;  # Query data
\q                          # Quit
```

### Database Migrations

```bash
# View current migration
docker exec job_tracker_backend alembic current

# View migration history
docker exec job_tracker_backend alembic history

# Rollback one migration
docker exec job_tracker_backend alembic downgrade -1
```

## Troubleshooting

### Port Already in Use

Edit `docker-compose.yml` to change ports:

```yaml
services:
  postgres:
    ports:
      - "5433:5432"  # Change first number
  backend:
    ports:
      - "8001:8000"
  frontend:
    ports:
      - "4201:4200"
```

### Database Connection Failed

```bash
# Check PostgreSQL is running
docker-compose ps postgres

# View logs
docker-compose logs postgres

# Restart database
docker-compose restart postgres
```

### Backend Not Starting

```bash
# View logs
docker-compose logs backend

# Rebuild
docker-compose up --build backend
```

### Frontend Not Loading

```bash
# View logs
docker-compose logs frontend

# Rebuild
docker-compose up --build frontend
```

### Clear Everything and Start Fresh

```bash
# Stop and remove all containers and volumes
docker-compose down -v

# Rebuild and start
docker-compose up --build -d

# Run migrations
docker exec job_tracker_backend alembic upgrade head
```

## Next Steps

- Explore the frontend at http://localhost:4200
- Check API documentation in README.md
- Review database schema in README.md
- Add your own companies and job postings

## Development

For local development without Docker, see README.md for detailed setup instructions.
