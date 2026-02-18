#!/usr/bin/env python3
"""Test application update"""
from app import create_app
from app.models import Application
from app.database import db
from datetime import date

app = create_app()

with app.app_context():
    # Get first application
    application = Application.query.first()
    
    if application:
        print(f"Found application: {application.id}")
        print(f"Current status: {application.status}")
        
        # Try to update status
        application.status = "In Progress"
        db.session.commit()
        
        print(f"Updated status: {application.status}")
        print("✅ Update successful!")
    else:
        print("No applications found")
