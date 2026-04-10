from flask import Blueprint, request, jsonify, session
from functools import wraps

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

/
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Login required'}), 401
        return f(*args, **kwargs)
    return decorated_function


@auth_bp.route('/login', methods=['POST'])
def login():
    """Handle user login"""
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    # TODO: Validate credentials against database
    # TODO: Hash password comparison
    
    if not email or not password:
        return jsonify({'error': 'Email and password required'}), 400
    
    # Placeholder: Replace with actual user lookup
    session['user_id'] = 1
    session['email'] = email
    
    return jsonify({'message': 'Login successful'}), 200


@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    """Handle user logout"""
    session.clear()
    return jsonify({'message': 'Logout successful'}), 200


@auth_bp.route('/signup', methods=['POST'])
def signup():
    """Handle user registration"""
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({'error': 'Email and password required'}), 400
    
    # TODO: Validate email format
    # TODO: Check if user exists
    # TODO: Hash password and store in database
    
    return jsonify({'message': 'Signup successful'}), 201