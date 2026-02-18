# Job Application Tracker

A full-stack application to track job applications with Python/Flask backend, Angular 18 frontend, and PostgreSQL database.

## Features

- User management
- Company management (separate from job postings)
- Job posting management with optional requisition IDs
- Application submission and status tracking (Applied, In Progress, Rejected)
- Link applications to specific job postings
- Track salary requested and referrals per application
- RESTful API with validation
- Docker containerization
- Database migrations with Alembic

## Workflow

1. **Add Companies** - Create company records (just the name)
2. **Add Job Postings** - Create job postings for companies with position, optional requisition ID, description, and salary range
3. **Add Applications** - Create applications linking users to specific job postings, with referral and salary requested information

## Tech Stack

### Backend
- Python 3.12
- Flask 3.0
- SQLAlchemy 2.0
- PostgreSQL 15
- Alembic (migrations)
- Marshmallow (validation)
- Gunicorn (WSGI server)

### Frontend
- Angular 18
- TypeScript
- Angular Material
- RxJS

### DevOps
- Docker & Docker Compose
- Nginx (reverse proxy)

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 20+ (for local frontend development)
- Python 3.12+ (for local backend development)

### Running with Docker

1. Clone the repository

2. Copy environment file:
   ```bash
   cp .env.example .env
   ```

3. Start all services:
   ```bash
   docker-compose up --build -d
   ```

4. Run database migrations:
   ```bash
   # Generate initial migration (first time only)
   docker exec job_tracker_backend alembic revision --autogenerate -m "Initial migration"
   
   # Apply migrations
   docker exec job_tracker_backend alembic upgrade head
   ```
   
   Or use the helper script:
   ```bash
   chmod +x scripts/migrate.sh
   ./scripts/migrate.sh generate "Initial migration"
   ./scripts/migrate.sh upgrade
   ```

5. Access the application:
   - Backend API: http://localhost:8000
   - Frontend: http://localhost:4200
   - Health check: http://localhost:8000/health

6. View logs:
   ```bash
   docker-compose logs -f
   ```

7. Stop services:
   ```bash
   docker-compose down
   ```

### Running Locally

#### Backend

1. Create virtual environment:
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set environment variables:
   ```bash
   export DATABASE_URL=postgresql://jobtracker:jobtracker123@localhost:5432/job_tracker
   export FLASK_ENV=development
   ```

4. Run migrations:
   ```bash
   alembic upgrade head
   ```

5. Start the server:
   ```bash
   python wsgi.py
   ```

#### Frontend

1. Install dependencies:
   ```bash
   cd frontend
   npm install
   ```

2. Start development server:
   ```bash
   npm start
   ```

## API Endpoints

### Users
- `POST /api/users` - Create user
- `GET /api/users` - List all users
- `GET /api/users/{id}` - Get user by ID
- `PUT /api/users/{id}` - Update user
- `DELETE /api/users/{id}` - Delete user

### Companies
- `POST /api/companies` - Create company (name only)
- `GET /api/companies` - List all companies
- `GET /api/companies/{id}` - Get company by ID
- `PUT /api/companies/{id}` - Update company
- `DELETE /api/companies/{id}` - Delete company

### Job Details
- `POST /api/job-details` - Create job posting
- `GET /api/job-details` - List all job postings
- `GET /api/job-details/{id}` - Get job posting by ID
- `PUT /api/job-details/{id}` - Update job posting
- `DELETE /api/job-details/{id}` - Delete job posting

Query parameters for listing:
- `company_id` - Filter by company
- `requisition_id` - Filter by requisition ID

### Applications
- `POST /api/applications` - Create application
- `GET /api/applications` - List applications (with filters)
- `GET /api/applications/{id}` - Get application by ID
- `PUT /api/applications/{id}` - Update application
- `DELETE /api/applications/{id}` - Delete application

Query parameters for listing:
- `user_id` - Filter by user
- `status` - Filter by status (Applied, In Progress, Rejected)
- `date_from` - Filter by start date
- `date_to` - Filter by end date

## Database Schema

### Users Table
- `id` (Primary Key)
- `name` (String, required)

### Companies Table
- `id` (Primary Key)
- `company_name` (String, required, unique)

### Job Details Table
- `id` (Primary Key)
- `company_id` (Foreign Key → companies.id)
- `requisition_id` (String, optional, indexed)
- `position` (String, required)
- `description` (Text, optional)
- `salary_range` (String, optional)

### Applications Table
- `id` (Primary Key)
- `user_id` (Foreign Key → users.id)
- `job_id` (Foreign Key → job_details.id)
- `apply_date` (Date, required)
- `salary_requested` (Float, optional)
- `referral` (String, optional)
- `status` (Enum: Applied, In Progress, Rejected)

## Development

### Database Migrations

#### Using Docker (Recommended)

Using the helper script:
```bash
# Generate a new migration
./scripts/migrate.sh generate "Description of changes"

# Apply all pending migrations
./scripts/migrate.sh upgrade

# Rollback last migration
./scripts/migrate.sh downgrade

# View migration history
./scripts/migrate.sh history
```

Or directly with docker exec:
```bash
# Generate migration
docker exec job_tracker_backend alembic revision --autogenerate -m "Description"

# Apply migrations
docker exec job_tracker_backend alembic upgrade head

# Rollback
docker exec job_tracker_backend alembic downgrade -1
```

#### Local Development

```bash
cd backend
# Generate migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1

# View history
alembic history
```

### Running Tests

Backend tests:
```bash
cd backend
pytest
```

Frontend tests:
```bash
cd frontend
npm test
```

## Project Structure

```
application_tracker/
├── backend/
│   ├── app/
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Marshmallow schemas
│   │   ├── services/        # Business logic
│   │   ├── routes/          # API endpoints
│   │   ├── config.py        # Configuration
│   │   └── database.py      # Database setup
│   ├── alembic/             # Database migrations
│   ├── tests/               # Backend tests
│   ├── requirements.txt
│   ├── Dockerfile
│   └── wsgi.py             # WSGI entry point
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── core/        # Core services
│   │   │   ├── shared/      # Shared components
│   │   │   └── features/    # Feature modules
│   │   └── environments/
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml
└── README.md
```

## Environment Variables

See `.env.example` for all available environment variables.

Key variables:
- `DATABASE_URL` - PostgreSQL connection string
- `FLASK_ENV` - Environment (development/production)
- `SECRET_KEY` - Flask secret key
- `CORS_ORIGINS` - Allowed CORS origins

**Security Note:**
- Never commit `.env` file to git (already in `.gitignore`)
- Use strong passwords in production
- Change `SECRET_KEY` to a random string in production
- The `.env.example` file contains placeholder values only

## License

MIT
