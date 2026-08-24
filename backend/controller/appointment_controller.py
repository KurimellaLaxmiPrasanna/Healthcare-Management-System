from flask import Blueprint, request, jsonify

from vo.appointment_vo import AppointmentVO
from service.appointment_service import AppointmentService

appointment_bp = Blueprint("appointment", __name__)

@appointment_bp.route("/appointment", methods=["POST"])
def book_appointment():

    data = request.get_json()

    appointment = AppointmentVO(
        patient_name=data["patient_name"],
        doctor_name=data["doctor_name"],
        appointment_date=data["appointment_date"],
        appointment_time=data["appointment_time"],
        reason=data["reason"]
    )

    message = AppointmentService.book_appointment(appointment)

    return jsonify({
        "message": message
    })