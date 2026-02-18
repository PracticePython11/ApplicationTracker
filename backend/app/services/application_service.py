"""
Application service - Business logic for application operations
"""
from app.database import db
from app.models.application import Application
from sqlalchemy.exc import SQLAlchemyError

class ApplicationService:
    """Service class for application-related operations"""
    
    @staticmethod
    def create_application(app_data):
        """Create a new application"""
        try:
            application = Application(**app_data)
            db.session.add(application)
            db.session.commit()
            # Refresh to load the company relationship
            db.session.refresh(application)
            return application
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def get_application(app_id):
        """Get application by ID with company data"""
        return db.session.query(Application).filter_by(id=app_id).first()
    
    @staticmethod
    def update_application(app_id, app_data):
        """Update application"""
        application = db.session.get(Application, app_id)
        if not application:
            return None
        
        try:
            for key, value in app_data.items():
                setattr(application, key, value)
            db.session.commit()
            db.session.refresh(application)
            return application
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def delete_application(app_id):
        """Delete application"""
        application = db.session.get(Application, app_id)
        if not application:
            return False
        
        try:
            db.session.delete(application)
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def list_applications(filters=None):
        """List applications with optional filters"""
        query = db.session.query(Application)
        
        if filters:
            if 'user_id' in filters:
                query = query.filter(Application.user_id == filters['user_id'])
            if 'status' in filters:
                query = query.filter(Application.status == filters['status'])
            if 'date_from' in filters:
                query = query.filter(Application.apply_date >= filters['date_from'])
            if 'date_to' in filters:
                query = query.filter(Application.apply_date <= filters['date_to'])
            if 'job_id' in filters:
                query = query.filter(Application.job_id == filters['job_id'])
        
        # Default sort by apply_date descending
        query = query.order_by(Application.apply_date.desc())
        
        return query.all()
    
    @staticmethod
    def get_applications_by_user(user_id, filters=None):
        """Get all applications for a specific user"""
        if filters is None:
            filters = {}
        filters['user_id'] = user_id
        return ApplicationService.list_applications(filters)
