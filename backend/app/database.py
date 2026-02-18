"""
Database configuration and session management
"""
import os
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    """Base class for all database models"""
    pass

# Initialize SQLAlchemy with custom base class
db = SQLAlchemy(model_class=Base)

def init_db(app):
    """Initialize database with Flask app"""
    db.init_app(app)
    
def get_db_uri():
    """Get database URI from environment variables"""
    return os.getenv(
        'DATABASE_URL',
        'postgresql://jobtracker:jobtracker123@localhost:5432/job_tracker'
    )
