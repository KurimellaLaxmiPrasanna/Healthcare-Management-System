from flask import Blueprint, jsonify
from service.doctors_service import DoctorsService

doctors_bp = Blueprint("doctors", __name__)


@doctors_bp.route("/doctors", methods=["GET"])
def get_doctors():

    doctors = DoctorsService.get_all_doctors()

    return jsonify(doctors)