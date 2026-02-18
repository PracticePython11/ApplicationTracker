"""
Application validation schemas
"""
from marshmallow import Schema, fields, validate
from datetime import date

class ApplicationSchema(Schema):
    """Schema for Application model serialization"""
    id = fields.Int(dump_only=True)
    user_id = fields.Int(required=True)
    requisition_id = fields.Str(allow_none=True, validate=validate.Length(max=255))
    apply_date = fields.Date(required=True)
    expected_salary = fields.Float(allow_none=True, validate=validate.Range(min=0.01))
    referral = fields.Str(allow_none=True, validate=validate.Length(max=500))
    status = fields.Str(
        required=True,
        validate=validate.OneOf(['Applied', 'In Progress', 'Rejected'])
    )
    company = fields.Nested('CompanySchema', dump_only=True, allow_none=True)

class ApplicationCreateSchema(Schema):
    """Schema for creating a new application"""
    user_id = fields.Int(required=True)
    requisition_id = fields.Str(allow_none=True, validate=validate.Length(max=255))
    apply_date = fields.Date(load_default=date.today)
    expected_salary = fields.Float(allow_none=True, validate=validate.Range(min=0.01))
    referral = fields.Str(allow_none=True, validate=validate.Length(max=500))
    status = fields.Str(
        load_default='Applied',
        validate=validate.OneOf(['Applied', 'In Progress', 'Rejected'])
    )

class ApplicationUpdateSchema(Schema):
    """Schema for updating an application"""
    requisition_id = fields.Str(allow_none=True, required=False, validate=validate.Length(max=255))
    apply_date = fields.Date(required=False)
    expected_salary = fields.Float(allow_none=True, required=False, validate=validate.Range(min=0.01))
    referral = fields.Str(allow_none=True, required=False, validate=validate.Length(max=500))
    status = fields.Str(required=False, validate=validate.OneOf(['Applied', 'In Progress', 'Rejected']))
