from database.db_connection import get_connection


class AppointmentService:

    @staticmethod
    def book_appointment(appointment):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO appointments
        (patient_name, doctor_name, appointment_date, appointment_time, reason)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            appointment.patient_name,
            appointment.doctor_name,
            appointment.appointment_date,
            appointment.appointment_time,
            appointment.reason
        )

        cursor.execute(query, values)

        connection.commit()

        cursor.close()
        connection.close()

        return "Appointment Booked Successfully"