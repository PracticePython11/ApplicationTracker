#!/usr/bin/env python3
"""Quick API test"""
from app import create_app
from app.models import User, Company, Application
from app.database import db
from datetime import date

app = create_app()

with app.app_context():
    # Create a user
    user = User(name='John Doe')
    db.session.add(user)
    db.session.commit()
    print(f"✓ Created user: {user.id} - {user.name}")
    
    # Create a company
    company = Company(
        company_name='Tech Corp',
        requisition_id='REQ-001',
        position='Software Engineer',
        salary_range='$100k-$150k',
        description_link='https://example.com/job'
    )
    db.session.add(company)
    db.session.commit()
    print(f"✓ Created company: {company.id} - {company.company_name}")
    
    # Create an application
    application = Application(
        user_id=user.id,
        requisition_id='REQ-001',
        apply_date=date(2024, 1, 15),
        expected_salary=120000.0,
        referral='Jane Smith',
        status='Applied'
    )
    db.session.add(application)
    db.session.commit()
    print(f"✓ Created application: {application.id} - Status: {application.status}")
    
    # Query all users
    users = User.query.all()
    print(f"\n✓ Total users: {len(users)}")
    
    # Query all companies
    companies = Company.query.all()
    print(f"✓ Total companies: {len(companies)}")
    
    # Query all applications
    applications = Application.query.all()
    print(f"✓ Total applications: {len(applications)}")
    
    print("\n✅ All database operations successful!")
