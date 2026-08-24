from flask import Flask
from flask_cors import CORS

from controller.registration_controller import registration_bp
from controller.login_controller import login_bp
from controller.patient_controller import patient_bp
from controller.records_controller import records_bp
from controller.appointment_controller import appointment_bp
from controller.appointment_records_controller import appointment_records_bp
from controller.doctors_controller import doctors_bp
from controller.search_patient_controller import search_patient_bp
from controller.update_patient_controller import update_patient_bp
from controller.delete_patient_controller import delete_patient_bp
from controller.dashboard_controller import dashboard_bp
from controller.pdf_controller import pdf_bp

app = Flask(__name__)
CORS(app)

# ==========================
# Register Blueprints
# ==========================

# User Registration
app.register_blueprint(registration_bp)

# User Login
app.register_blueprint(login_bp)

# Patient Registration
app.register_blueprint(patient_bp)

# Patient Records
app.register_blueprint(records_bp)

# Book Appointment
app.register_blueprint(appointment_bp)

# Appointment Records
app.register_blueprint(appointment_records_bp)

# Doctors List
app.register_blueprint(doctors_bp)

# Search Patient
app.register_blueprint(search_patient_bp)

# Update Patient
app.register_blueprint(update_patient_bp)

# Delete Patient
app.register_blueprint(delete_patient_bp)

# Dashboard Statistics
app.register_blueprint(dashboard_bp)

# Download PDF
app.register_blueprint(pdf_bp)

# ==========================
# Run Application
# ==========================

if __name__ == "__main__":
    app.run(debug=True)