from flask import Blueprint, request, jsonify
from service.login_service import LoginService

login_bp = Blueprint("login", __name__)

@login_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    message = LoginService.login_user(
        data["username"],
        data["password"]
    )

    return jsonify({
        "message": message
    })