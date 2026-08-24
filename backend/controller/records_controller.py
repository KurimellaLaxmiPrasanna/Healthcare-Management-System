from flask import Blueprint, jsonify
from service.records_service import RecordsService

records_bp = Blueprint("records", __name__)

@records_bp.route("/patients", methods=["GET"])
def get_patients():

    patients = RecordsService.get_all_patients()

    return jsonify(patients)