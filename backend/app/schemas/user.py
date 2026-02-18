"""
User validation schemas
"""
from marshmallow import Schema, fields, validate

class UserSchema(Schema):
    """Schema for User model serialization"""
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=255))

class UserCreateSchema(Schema):
    """Schema for creating a new user"""
    name = fields.Str(required=True, validate=validate.Length(min=1, max=255))

class UserUpdateSchema(Schema):
    """Schema for updating a user"""
    name = fields.Str(required=True, validate=validate.Length(min=1, max=255))
