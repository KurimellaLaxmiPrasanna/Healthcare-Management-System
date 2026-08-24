from flask import Blueprint, request, jsonify
from service.update_patient_service import UpdatePatientService

update_patient_bp = Blueprint("update_patient", __name__)


@update_patient_bp.route("/update_patient", methods=["PUT"])
def update_patient():

    data = request.get_json()

    message = UpdatePatientService.update_patient(data)

    return jsonify({
        "message": message
    })