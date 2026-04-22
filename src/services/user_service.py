from src.models.user import User
from src.app import db


class UserService:
    """Service layer for user operations."""

    @staticmethod
    def get_by_email(email):
        return User.query.filter_by(email=email).first()

    @staticmethod
    def get_by_username(username):
        return User.query.filter_by(username=username).first()

    @staticmethod
    def validate_email(email):
        """Basic email validation."""
        # TODO: Use a proper email validation library
        return "@" in email and "." in email

    @staticmethod
    def validate_password(password):
        """Check password meets minimum requirements.

        Requirements:
        - At least 8 characters
        - Contains at least one uppercase letter
        - Contains at least one digit
        """
        if len(password) < 8:
            return False, "Password must be at least 8 characters"
        if not any(c.isupper() for c in password):
            return False, "Password must contain an uppercase letter"
        if not any(c.isdigit() for c in password):
            return False, "Password must contain a digit"
        return True, None

    @staticmethod
    def search_users(query_str):
        """Search users by username or email."""
        # TODO: Implement this
        pass
