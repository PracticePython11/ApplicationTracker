"""
Company validation schemas
"""
from marshmallow import Schema, fields, validate

class CompanySchema(Schema):
    """Schema for Company model serialization"""
    id = fields.Int(dump_only=True)
    company_name = fields.Str(required=True, validate=validate.Length(min=1, max=255))

class CompanyCreateSchema(Schema):
    """Schema for creating a new company"""
    company_name = fields.Str(required=True, validate=validate.Length(min=1, max=255))

class CompanyUpdateSchema(Schema):
    """Schema for updating a company"""
    company_name = fields.Str(validate=validate.Length(min=1, max=255))
