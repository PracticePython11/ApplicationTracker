"""
JobDetails validation schemas
"""
from marshmallow import Schema, fields, validate

class JobDetailsSchema(Schema):
    """Schema for JobDetails model serialization"""
    id = fields.Int(dump_only=True)
    requisition_id = fields.Str(allow_none=True, validate=validate.Length(max=255))
    company_id = fields.Int(required=True)
    position = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    description = fields.Str(allow_none=True)
    salary_range = fields.Str(allow_none=True, validate=validate.Length(max=100))
    company = fields.Nested('CompanySchema', dump_only=True, allow_none=True)

class JobDetailsCreateSchema(Schema):
    """Schema for creating new job details"""
    requisition_id = fields.Str(allow_none=True, validate=validate.Length(max=255))
    company_id = fields.Int(required=True)
    position = fields.Str(required=True, validate=validate.Length(min=1, max=255))
    description = fields.Str(allow_none=True)
    salary_range = fields.Str(allow_none=True, validate=validate.Length(max=100))

class JobDetailsUpdateSchema(Schema):
    """Schema for updating job details"""
    requisition_id = fields.Str(allow_none=True, validate=validate.Length(max=255))
    company_id = fields.Int()
    position = fields.Str(validate=validate.Length(min=1, max=255))
    description = fields.Str(allow_none=True)
    salary_range = fields.Str(allow_none=True, validate=validate.Length(max=100))
