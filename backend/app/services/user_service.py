"""
User service - Business logic for user operations
"""
from app.database import db
from app.models.user import User
from sqlalchemy.exc import SQLAlchemyError

class UserService:
    """Service class for user-related operations"""
    
    @staticmethod
    def create_user(user_data):
        """
        Create a new user
        
        Args:
            user_data (dict): User data containing 'name'
            
        Returns:
            User: Created user object
            
        Raises:
            ValueError: If validation fails
            SQLAlchemyError: If database operation fails
        """
        try:
            user = User(name=user_data['name'])
            db.session.add(user)
            db.session.commit()
            return user
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def get_user(user_id):
        """
        Get user by ID
        
        Args:
            user_id (int): User ID
            
        Returns:
            User: User object or None if not found
        """
        return db.session.get(User, user_id)
    
    @staticmethod
    def update_user(user_id, user_data):
        """
        Update user information
        
        Args:
            user_id (int): User ID
            user_data (dict): Updated user data
            
        Returns:
            User: Updated user object or None if not found
            
        Raises:
            SQLAlchemyError: If database operation fails
        """
        user = db.session.get(User, user_id)
        if not user:
            return None
        
        try:
            if 'name' in user_data:
                user.name = user_data['name']
            db.session.commit()
            return user
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def delete_user(user_id):
        """
        Delete user (cascades to applications)
        
        Args:
            user_id (int): User ID
            
        Returns:
            bool: True if deleted, False if not found
            
        Raises:
            SQLAlchemyError: If database operation fails
        """
        user = db.session.get(User, user_id)
        if not user:
            return False
        
        try:
            db.session.delete(user)
            db.session.commit()
            return True
        except SQLAlchemyError as e:
            db.session.rollback()
            raise e
    
    @staticmethod
    def list_users():
        """
        Get all users
        
        Returns:
            list: List of all users
        """
        return db.session.query(User).all()
