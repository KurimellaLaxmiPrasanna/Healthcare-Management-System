from database.db_connection import get_connection


class SearchPatientService:

    @staticmethod
    def search_patient(patient_name):

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT * FROM patients
        WHERE patient_name LIKE %s
        """

        cursor.execute(query, ('%' + patient_name + '%',))

        patients = cursor.fetchall()

        cursor.close()
        connection.close()

        return patients