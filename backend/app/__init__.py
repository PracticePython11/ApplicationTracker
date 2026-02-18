"""
Flask application factory
"""
from flask import Flask
from flask_cors import CORS
from app.config import config
from app.database import db
import os

def create_app(config_name=None):
    """Create and configure Flask application"""
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": app.config['CORS_ORIGINS']}})
    
    # Register blueprints
    from app.routes.users import users_bp
    from app.routes.applications import applications_bp
    from app.routes.companies import companies_bp
    from app.routes.job_details import job_details_bp
    
    app.register_blueprint(users_bp, url_prefix='/api/users')
    app.register_blueprint(applications_bp, url_prefix='/api/applications')
    app.register_blueprint(companies_bp, url_prefix='/api/companies')
    app.register_blueprint(job_details_bp, url_prefix='/api/job-details')
    
    # Health check endpoint
    @app.route('/health')
    def health():
        return {'status': 'healthy'}, 200
    
    return app
