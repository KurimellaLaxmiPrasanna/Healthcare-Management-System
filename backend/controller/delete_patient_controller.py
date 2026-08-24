from flask import Blueprint, jsonify
from service.delete_patient_service import DeletePatientService

delete_patient_bp = Blueprint("delete_patient", __name__)


@delete_patient_bp.route("/delete_patient/<int:patient_id>", methods=["DELETE"])
def delete_patient(patient_id):

    message = DeletePatientService.delete_patient(patient_id)

    return jsonify({
        "message": message
    })