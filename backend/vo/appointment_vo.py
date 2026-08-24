class AppointmentVO:

    def __init__(self, patient_name, doctor_name,
                 appointment_date, appointment_time, reason):

        self.patient_name = patient_name
        self.doctor_name = doctor_name
        self.appointment_date = appointment_date
        self.appointment_time = appointment_time
        self.reason = reason