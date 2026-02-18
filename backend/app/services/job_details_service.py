"""
JobDetails service - Business logic for job details operations
"""
from app.database import db
from app.models.job_details import JobDetails
from sqlalchemy.exc import SQLAlchemyError

class JobDetailsService:
    """Service class for job details-related operations"""
    
    @staticmethod
    def create_job_details(job_data):
        """Create new job details"""
        try:
            job_details = JobDetails(**job_data)
            db.session.add(job_details)
            db.session.commit()
            db.session.refresh(job_details)
            return job_details
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def get_job_details(job_id):
        """Get job details by ID"""
        return db.session.query(JobDetails).filter_by(id=job_id).first()
    
    @staticmethod
    def update_job_details(job_id, job_data):
        """Update job details"""
        job_details = db.session.get(JobDetails, job_id)
        if not job_details:
            return None
        
        try:
            for key, value in job_data.items():
                setattr(job_details, key, value)
            db.session.commit()
            db.session.refresh(job_details)
            return job_details
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def delete_job_details(job_id):
        """Delete job details"""
        job_details = db.session.get(JobDetails, job_id)
        if not job_details:
            return False
        
        try:
            db.session.delete(job_details)
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def list_job_details(filters=None):
        """List job details with optional filters"""
        query = db.session.query(JobDetails)
        
        if filters:
            if 'company_id' in filters:
                query = query.filter(JobDetails.company_id == filters['company_id'])
            if 'requisition_id' in filters:
                query = query.filter(JobDetails.requisition_id == filters['requisition_id'])
        
        return query.all()
