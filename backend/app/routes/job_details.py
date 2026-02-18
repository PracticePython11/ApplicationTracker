"""
JobDetails API routes
"""
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from app.services.job_details_service import JobDetailsService
from app.schemas.job_details import JobDetailsSchema, JobDetailsCreateSchema, JobDetailsUpdateSchema

job_details_bp = Blueprint('job_details', __name__)

job_details_schema = JobDetailsSchema()
job_details_create_schema = JobDetailsCreateSchema()
job_details_update_schema = JobDetailsUpdateSchema()

@job_details_bp.route('', methods=['POST'])
def create_job_details():
    """Create new job details"""
    try:
        data = job_details_create_schema.load(request.json)
        job_details = JobDetailsService.create_job_details(data)
        return jsonify(job_details_schema.dump(job_details)), 201
    except ValidationError as e:
        return jsonify({"error": "Validation Error", "details": e.messages}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@job_details_bp.route('/<int:job_id>', methods=['GET'])
def get_job_details(job_id):
    """Get job details by ID"""
    job_details = JobDetailsService.get_job_details(job_id)
    if not job_details:
        return jsonify({"error": "Job details not found"}), 404
    return jsonify(job_details_schema.dump(job_details)), 200

@job_details_bp.route('/<int:job_id>', methods=['PUT'])
def update_job_details(job_id):
    """Update job details"""
    try:
        data = job_details_update_schema.load(request.json)
        job_details = JobDetailsService.update_job_details(job_id, data)
        if not job_details:
            return jsonify({"error": "Job details not found"}), 404
        return jsonify(job_details_schema.dump(job_details)), 200
    except ValidationError as e:
        return jsonify({"error": "Validation Error", "details": e.messages}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@job_details_bp.route('/<int:job_id>', methods=['DELETE'])
def delete_job_details(job_id):
    """Delete job details"""
    try:
        deleted = JobDetailsService.delete_job_details(job_id)
        if not deleted:
            return jsonify({"error": "Job details not found"}), 404
        return '', 204
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@job_details_bp.route('', methods=['GET'])
def list_job_details():
    """List job details with optional filters"""
    filters = {}
    if request.args.get('company_id'):
        filters['company_id'] = int(request.args.get('company_id'))
    if request.args.get('requisition_id'):
        filters['requisition_id'] = request.args.get('requisition_id')
    
    job_details_list = JobDetailsService.list_job_details(filters)
    return jsonify([job_details_schema.dump(job) for job in job_details_list]), 200
