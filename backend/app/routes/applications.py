"""
Application API routes
"""
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from app.services.application_service import ApplicationService
from app.schemas.application import ApplicationSchema, ApplicationCreateSchema, ApplicationUpdateSchema

applications_bp = Blueprint('applications', __name__)

application_schema = ApplicationSchema()
application_create_schema = ApplicationCreateSchema()
application_update_schema = ApplicationUpdateSchema()

@applications_bp.route('', methods=['POST'])
def create_application():
    """Create a new application"""
    try:
        data = application_create_schema.load(request.json)
        application = ApplicationService.create_application(data)
        return jsonify(application_schema.dump(application)), 201
    except ValidationError as e:
        return jsonify({"error": "Validation Error", "details": e.messages}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@applications_bp.route('/<int:app_id>', methods=['GET'])
def get_application(app_id):
    """Get application by ID"""
    application = ApplicationService.get_application(app_id)
    if not application:
        return jsonify({"error": "Application not found"}), 404
    return jsonify(application_schema.dump(application)), 200

@applications_bp.route('/<int:app_id>', methods=['PUT'])
def update_application(app_id):
    """Update application"""
    try:
        print(f"Received update request for app {app_id}")
        print(f"Request data: {request.json}")
        data = application_update_schema.load(request.json)
        print(f"Validated data: {data}")
        application = ApplicationService.update_application(app_id, data)
        if not application:
            return jsonify({"error": "Application not found"}), 404
        return jsonify(application_schema.dump(application)), 200
    except ValidationError as e:
        print(f"Validation error: {e.messages}")
        return jsonify({"error": "Validation Error", "details": e.messages}), 400
    except Exception as e:
        print(f"Exception: {str(e)}")
        return jsonify({"error": str(e)}), 500

@applications_bp.route('/<int:app_id>', methods=['DELETE'])
def delete_application(app_id):
    """Delete application"""
    try:
        deleted = ApplicationService.delete_application(app_id)
        if not deleted:
            return jsonify({"error": "Application not found"}), 404
        return '', 204
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@applications_bp.route('', methods=['GET'])
def list_applications():
    """List applications with optional filters"""
    filters = {}
    if request.args.get('user_id'):
        filters['user_id'] = int(request.args.get('user_id'))
    if request.args.get('status'):
        filters['status'] = request.args.get('status')
    if request.args.get('date_from'):
        filters['date_from'] = request.args.get('date_from')
    if request.args.get('date_to'):
        filters['date_to'] = request.args.get('date_to')
    
    applications = ApplicationService.list_applications(filters)
    return jsonify([application_schema.dump(app) for app in applications]), 200
