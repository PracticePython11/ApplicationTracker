"""
User API routes
"""
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from app.services.user_service import UserService
from app.schemas.user import UserSchema, UserCreateSchema, UserUpdateSchema

users_bp = Blueprint('users', __name__)

user_schema = UserSchema()
user_create_schema = UserCreateSchema()
user_update_schema = UserUpdateSchema()

@users_bp.route('', methods=['POST'])
def create_user():
    """Create a new user"""
    try:
        data = user_create_schema.load(request.json)
        user = UserService.create_user(data)
        return jsonify(user_schema.dump(user)), 201
    except ValidationError as e:
        return jsonify({"error": "Validation Error", "details": e.messages}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@users_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user by ID"""
    user = UserService.get_user(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user_schema.dump(user)), 200

@users_bp.route('/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    """Update user"""
    try:
        data = user_update_schema.load(request.json)
        user = UserService.update_user(user_id, data)
        if not user:
            return jsonify({"error": "User not found"}), 404
        return jsonify(user_schema.dump(user)), 200
    except ValidationError as e:
        return jsonify({"error": "Validation Error", "details": e.messages}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@users_bp.route('/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    """Delete user"""
    try:
        deleted = UserService.delete_user(user_id)
        if not deleted:
            return jsonify({"error": "User not found"}), 404
        return '', 204
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@users_bp.route('', methods=['GET'])
def list_users():
    """List all users"""
    users = UserService.list_users()
    return jsonify([user_schema.dump(user) for user in users]), 200
