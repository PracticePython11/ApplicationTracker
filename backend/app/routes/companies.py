"""
Company API routes
"""
from flask import Blueprint, request, jsonify
from marshmallow import ValidationError
from app.services.company_service import CompanyService
from app.schemas.company import CompanySchema, CompanyCreateSchema, CompanyUpdateSchema

companies_bp = Blueprint('companies', __name__)

company_schema = CompanySchema()
company_create_schema = CompanyCreateSchema()
company_update_schema = CompanyUpdateSchema()

@companies_bp.route('', methods=['POST'])
def create_company():
    """Create a new company"""
    try:
        data = company_create_schema.load(request.json)
        company = CompanyService.create_company(data)
        return jsonify(company_schema.dump(company)), 201
    except ValidationError as e:
        return jsonify({"error": "Validation Error", "details": e.messages}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@companies_bp.route('/<int:company_id>', methods=['GET'])
def get_company(company_id):
    """Get company by ID"""
    company = CompanyService.get_company(company_id)
    if not company:
        return jsonify({"error": "Company not found"}), 404
    return jsonify(company_schema.dump(company)), 200

@companies_bp.route('/by-requisition/<string:requisition_id>', methods=['GET'])
def get_company_by_requisition(requisition_id):
    """Get company by requisition ID"""
    company = CompanyService.get_company_by_requisition(requisition_id)
    if not company:
        return jsonify({"error": "Company not found"}), 404
    return jsonify(company_schema.dump(company)), 200

@companies_bp.route('/<int:company_id>', methods=['PUT'])
def update_company(company_id):
    """Update company"""
    try:
        data = company_update_schema.load(request.json)
        company = CompanyService.update_company(company_id, data)
        if not company:
            return jsonify({"error": "Company not found"}), 404
        return jsonify(company_schema.dump(company)), 200
    except ValidationError as e:
        return jsonify({"error": "Validation Error", "details": e.messages}), 400
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@companies_bp.route('/<int:company_id>', methods=['DELETE'])
def delete_company(company_id):
    """Delete company"""
    try:
        deleted = CompanyService.delete_company(company_id)
        if not deleted:
            return jsonify({"error": "Company not found"}), 404
        return '', 204
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@companies_bp.route('', methods=['GET'])
def list_companies():
    """List all companies"""
    companies = CompanyService.list_companies()
    return jsonify([company_schema.dump(company) for company in companies]), 200
