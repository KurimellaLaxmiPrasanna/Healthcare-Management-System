from flask import Blueprint, request, jsonify

from vo.registration_vo import RegistrationVO
from service.registration_service import RegistrationService

registration_bp = Blueprint("registration", __name__)

@registration_bp.route("/register", methods=["POST"])
def register():

    data = request.get_json()

    registration = RegistrationVO(
        first_name=data["first_name"],
        last_name=data["last_name"],
        username=data["username"],
        email=data["email"],
        mobile=data["mobile"],
        password=data["password"]
    )

    message = RegistrationService.register_user(registration)

    return jsonify({
        "message": message
    })