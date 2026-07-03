from functools import wraps
from ..services.auth_service import JwtProvider
from flask import current_app, request, jsonify

def login_required(func):
    @wraps(func)
    
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization")
        if not auth_header:
            return jsonify({"error": "missing token"}), 401
        parts = auth_header.split(" ")
        if len(parts) != 2 or parts[0] != "Bearer":
            return jsonify({"error": "invalid authorization format"}), 401
        token = parts[1]
        payload = current_app.jwtprovider.token_decode(token)
        
        request.user = payload
        
        return func(*args, **kwargs)
    return wrapper
