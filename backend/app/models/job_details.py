"""
JobDetails model
"""
from sqlalchemy import Integer, String, Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List
from app.database import db

class JobDetails(db.Model):
    """JobDetails model for storing job posting information"""
    __tablename__ = 'job_details'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    requisition_id: Mapped[str | None] = mapped_column(String(255), nullable=True, index=True)
    company_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey('companies.id', ondelete='CASCADE'),
        nullable=False
    )
    position: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    salary_range: Mapped[str | None] = mapped_column(String(100), nullable=True)
    
    # Relationships
    company: Mapped["Company"] = relationship("Company", back_populates="job_details")
    applications: Mapped[List["Application"]] = relationship(
        "Application",
        back_populates="job_details",
        cascade="all, delete-orphan"
    )
    
    def __repr__(self):
        return f"<JobDetails(id={self.id}, company_id={self.company_id}, position='{self.position}')>"
