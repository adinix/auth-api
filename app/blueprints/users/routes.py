from flask import jsonify, request, current_app
from .schemas import UserAuth
from pydantic import ValidationError

from . import users_bp
from ...utils.decorators import login_required


@users_bp.route("/register", methods=["POST"])
def register_user():
    try:
        body = UserAuth(**request.get_json())
    except ValidationError as e:
        return {"validation_error": {"body_params": e.errors(include_input=False)}}, 400
    current_app.user_service.create_user(body.username, body.password)
    # If I want to generate token here, I need to get user id from create_user function, make a payload(dictionary consist of username and id, then generate token)
    return jsonify({"message": "success"})


@users_bp.route("/login", methods=["POST"])
def login_user():
    try:
        body = UserAuth(**request.get_json())
    except ValidationError as e:
        return {"validation_error": {"body_params": e.errors(include_input=False)}}, 400
    
    result = current_app.user_service.load_user(body.username, body.password)
    if result:
        payload = {
            "username": result["username"],
            "id": result["id"]
        }
        token = current_app.jwtprovider.token_generate(payload)
        return jsonify({"token":token, "message": "Login successfully!"}), 200
    else:
        return jsonify({"message": "user is not existed!"}), 401


@users_bp.route("/profile/", methods=["GET"])
@login_required
def get_user_profile():
    id = request.user["id"]
    data = current_app.db.find_user_by_id(id)
    return jsonify({"id": data["id"], "username": data["username"]})
