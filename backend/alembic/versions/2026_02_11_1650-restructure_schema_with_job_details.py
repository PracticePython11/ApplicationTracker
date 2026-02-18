"""restructure schema with job_details table

Revision ID: a1b2c3d4e5f6
Revises: 0e831caf7540
Create Date: 2026-02-11 16:50:00.000000

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'a1b2c3d4e5f6'
down_revision = '0e831caf7540'
branch_labels = None
depends_on = None


def upgrade() -> None:
    # Create job_details table
    op.create_table('job_details',
        sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('requisition_id', sa.String(length=255), nullable=True),
        sa.Column('company_id', sa.Integer(), nullable=False),
        sa.Column('position', sa.String(length=255), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('salary_range', sa.String(length=100), nullable=True),
        sa.ForeignKeyConstraint(['company_id'], ['companies.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_job_details_requisition_id'), 'job_details', ['requisition_id'], unique=False)
    
    # Migrate data from companies to job_details
    # First, insert job details from existing companies
    op.execute("""
        INSERT INTO job_details (requisition_id, company_id, position, salary_range)
        SELECT requisition_id, id, position, salary_range
        FROM companies
    """)
    
    # Add temporary column to applications for migration
    op.add_column('applications', sa.Column('job_id', sa.Integer(), nullable=True))
    
    # Update applications to reference job_details instead of companies
    op.execute("""
        UPDATE applications a
        SET job_id = jd.id
        FROM job_details jd
        WHERE jd.company_id = a.company_id
    """)
    
    # Now make job_id non-nullable and add foreign key
    op.alter_column('applications', 'job_id', nullable=False)
    op.create_foreign_key('fk_applications_job_id', 'applications', 'job_details', ['job_id'], ['id'], ondelete='RESTRICT')
    
    # Rename expected_salary to salary_requested
    op.alter_column('applications', 'expected_salary', new_column_name='salary_requested')
    
    # Drop old company_id foreign key and column from applications
    op.drop_constraint('applications_company_id_fkey', 'applications', type_='foreignkey')
    op.drop_column('applications', 'company_id')
    
    # Clean up companies table - remove job-related columns
    op.drop_index('ix_companies_requisition_id', table_name='companies')
    op.drop_column('companies', 'requisition_id')
    op.drop_column('companies', 'position')
    op.drop_column('companies', 'salary_range')
    op.drop_column('companies', 'description_link')
    
    # Add unique constraint to company_name
    op.create_unique_constraint('uq_companies_company_name', 'companies', ['company_name'])


def downgrade() -> None:
    # Reverse the changes
    op.drop_constraint('uq_companies_company_name', 'companies', type_='unique')
    
    # Restore companies table structure
    op.add_column('companies', sa.Column('description_link', sa.String(length=500), nullable=True))
    op.add_column('companies', sa.Column('salary_range', sa.String(length=100), nullable=True))
    op.add_column('companies', sa.Column('position', sa.String(length=255), nullable=False, server_default=''))
    op.add_column('companies', sa.Column('requisition_id', sa.String(length=255), nullable=False, server_default=''))
    op.create_index('ix_companies_requisition_id', 'companies', ['requisition_id'], unique=True)
    
    # Add company_id back to applications
    op.add_column('applications', sa.Column('company_id', sa.Integer(), nullable=True))
    
    # Restore company_id values
    op.execute("""
        UPDATE applications a
        SET company_id = jd.company_id
        FROM job_details jd
        WHERE jd.id = a.job_id
    """)
    
    op.alter_column('applications', 'company_id', nullable=False)
    op.create_foreign_key('applications_company_id_fkey', 'applications', 'companies', ['company_id'], ['id'], ondelete='RESTRICT')
    
    # Rename salary_requested back to expected_salary
    op.alter_column('applications', 'salary_requested', new_column_name='expected_salary')
    
    # Drop job_id
    op.drop_constraint('fk_applications_job_id', 'applications', type_='foreignkey')
    op.drop_column('applications', 'job_id')
    
    # Drop job_details table
    op.drop_index('ix_job_details_requisition_id', table_name='job_details')
    op.drop_table('job_details')
