from flask import Blueprint, jsonify
from service.appointment_records_service import AppointmentRecordsService

appointment_records_bp = Blueprint("appointment_records", __name__)

@appointment_records_bp.route("/appointments", methods=["GET"])
def get_appointments():

    appointments = AppointmentRecordsService.get_all_appointments()

    for appointment in appointments:

        if appointment["appointment_date"]:
            appointment["appointment_date"] = appointment["appointment_date"].strftime("%Y-%m-%d")

        if appointment["appointment_time"]:
            appointment["appointment_time"] = str(appointment["appointment_time"])

    return jsonify(appointments)