"""
auth.py
Handles user authentication and role-based access
"""

from database import get_user_by_username

# -----------------------------------
# AUTHENTICATION
# -----------------------------------

def authenticate_user(username, password):
    """
    Validate username and password
    """
    user = get_user_by_username(username)

    if not user:
        return None

    if user["password"] != password:
        return None

    return user


# -----------------------------------
# ROLE CHECKS
# -----------------------------------

def is_admin(user):
    return user["role"] == "ADMIN"


def is_user(user):
    return user["role"] == "USER"


# -----------------------------------
# ACCESS CONTROL HELPERS
# -----------------------------------

def can_upload_soil_data(user, district_id):
    """
    Ensure user uploads data only for their district
    """
    return user["district_id"] == district_id


def can_view_district(user, district_id):
    """
    User can view only their district
    Admin can view all
    """
    if is_admin(user):
        return True
    return user["district_id"] == district_id
