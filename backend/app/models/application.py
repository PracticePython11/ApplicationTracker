"""
Application model
"""
from sqlalchemy import Integer, String, Date, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date
from app.database import db

class Application(db.Model):
    """Application model for storing job application information"""
    __tablename__ = 'applications'
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey('users.id', ondelete='CASCADE'),
        nullable=False
    )
    job_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey('job_details.id', ondelete='RESTRICT'),
        nullable=False
    )
    referral: Mapped[str | None] = mapped_column(String(500), nullable=True)
    salary_requested: Mapped[float | None] = mapped_column(Float, nullable=True)
    apply_date: Mapped[date] = mapped_column(Date, nullable=False)
    status: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        default='Applied'
    )
    
    # Relationships
    user: Mapped["User"] = relationship("User", back_populates="applications")
    job_details: Mapped["JobDetails"] = relationship("JobDetails", back_populates="applications")
    
    def __repr__(self):
        return f"<Application(id={self.id}, user_id={self.user_id}, job_id={self.job_id}, status='{self.status}')>"
