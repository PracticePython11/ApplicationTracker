"""
Company model
"""
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from app.database import db

class Company(db.Model):
    """Company model for storing company information"""
    __tablename__ = 'companies'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    company_name: Mapped[str] = mapped_column(String(255), nullable=False, unique=True)
    
    # Relationships
    job_details: Mapped[List["JobDetails"]] = relationship(
        "JobDetails",
        back_populates="company",
        cascade="all, delete-orphan"
    )
    
    def __repr__(self):
        return f"<Company(id={self.id}, company_name='{self.company_name}')>"
