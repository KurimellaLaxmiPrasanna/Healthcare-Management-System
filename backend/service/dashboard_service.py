from database.db_connection import get_connection


class DashboardService:

    @staticmethod
    def get_dashboard_data():

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT COUNT(*) AS total_patients FROM patients")
        total_patients = cursor.fetchone()["total_patients"]

        cursor.execute("SELECT COUNT(*) AS total_doctors FROM doctors")
        total_doctors = cursor.fetchone()["total_doctors"]

        cursor.execute("SELECT COUNT(*) AS total_appointments FROM appointments")
        total_appointments = cursor.fetchone()["total_appointments"]

        cursor.close()
        connection.close()

        return {
            "total_patients": total_patients,
            "total_doctors": total_doctors,
            "total_appointments": total_appointments
        }