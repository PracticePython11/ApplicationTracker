"""
Company service - Business logic for company operations
"""
from app.database import db
from app.models.company import Company
from sqlalchemy.exc import SQLAlchemyError

class CompanyService:
    """Service class for company-related operations"""
    
    @staticmethod
    def create_company(company_data):
        """Create a new company"""
        try:
            company = Company(**company_data)
            db.session.add(company)
            db.session.commit()
            return company
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def get_company(company_id):
        """Get company by ID"""
        return db.session.get(Company, company_id)
    
    @staticmethod
    def get_company_by_requisition(requisition_id):
        """Get company by requisition ID"""
        return db.session.query(Company).filter_by(
            requisition_id=requisition_id
        ).first()
    
    @staticmethod
    def update_company(company_id, company_data):
        """Update company"""
        company = db.session.get(Company, company_id)
        if not company:
            return None
        
        try:
            for key, value in company_data.items():
                setattr(company, key, value)
            db.session.commit()
            return company
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def delete_company(company_id):
        """Delete company"""
        company = db.session.get(Company, company_id)
        if not company:
            return False
        
        try:
            db.session.delete(company)
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def list_companies():
        """Get all companies"""
        return db.session.query(Company).all()
