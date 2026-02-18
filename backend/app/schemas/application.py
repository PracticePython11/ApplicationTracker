"""
Application validation schemas
"""
from marshmallow import Schema, fields, validate
from datetime import date

class UserNestedSchema(Schema):
    """Nested schema for user in application"""
    id = fields.Int()
    name = fields.Str()

class ApplicationSchema(Schema):
    """Schema for Application model serialization"""
    id = fields.Int(dump_only=True)
    user_id = fields.Int(required=True)
    job_id = fields.Int(required=True)
    apply_date = fields.Date(required=True)
    salary_requested = fields.Float(allow_none=True, validate=validate.Range(min=0.01))
    referral = fields.Str(allow_none=True, validate=validate.Length(max=500))
    status = fields.Str(
        required=True,
        validate=validate.OneOf(['Applied', 'In Progress', 'Rejected'])
    )
    user = fields.Nested(UserNestedSchema, dump_only=True, allow_none=True)
    job_details = fields.Nested('JobDetailsSchema', dump_only=True, allow_none=True)

class ApplicationCreateSchema(Schema):
    """Schema for creating a new application"""
    user_id = fields.Int(required=True)
    job_id = fields.Int(required=True)
    apply_date = fields.Date(load_default=date.today)
    salary_requested = fields.Float(allow_none=True, validate=validate.Range(min=0.01))
    referral = fields.Str(allow_none=True, validate=validate.Length(max=500))
    status = fields.Str(
        load_default='Applied',
        validate=validate.OneOf(['Applied', 'In Progress', 'Rejected'])
    )

class ApplicationUpdateSchema(Schema):
    """Schema for updating an application"""
    user_id = fields.Int(required=False)
    job_id = fields.Int(required=False)
    apply_date = fields.Date(required=False)
    salary_requested = fields.Float(allow_none=True, required=False, validate=validate.Range(min=0.01))
    referral = fields.Str(allow_none=True, required=False, validate=validate.Length(max=500))
    status = fields.Str(required=False, validate=validate.OneOf(['Applied', 'In Progress', 'Rejected']))
