from flask import Blueprint, request, jsonify
from service.search_patient_service import SearchPatientService

search_patient_bp = Blueprint("search_patient", __name__)


@search_patient_bp.route("/search_patient", methods=["GET"])
def search_patient():

    patient_name = request.args.get("patient_name")

    patients = SearchPatientService.search_patient(patient_name)

    return jsonify(patients)