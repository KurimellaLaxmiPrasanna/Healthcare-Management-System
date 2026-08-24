from database.db_connection import get_connection


class AppointmentRecordsService:

    @staticmethod
    def get_all_appointments():

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM appointments"

        cursor.execute(query)

        appointments = cursor.fetchall()

        cursor.close()
        connection.close()

        return appointments