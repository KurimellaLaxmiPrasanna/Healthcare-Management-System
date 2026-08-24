from flask import Blueprint, request, jsonify
from vo.patient_vo import PatientVO
from service.patient_service import PatientService

patient_bp = Blueprint("patient", __name__)

@patient_bp.route("/patient", methods=["POST"])
def register_patient():

    data = request.get_json()

    patient = PatientVO(
        patient_name=data["patient_name"],
        age=data["age"],
        gender=data["gender"],
        blood_group=data["blood_group"],
        mobile=data["mobile"],
        address=data["address"],
        disease=data["disease"]
    )

    message = PatientService.register_patient(patient)

    return jsonify({
        "message": message
    })