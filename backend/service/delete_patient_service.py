from database.db_connection import get_connection


class DeletePatientService:

    @staticmethod
    def delete_patient(patient_id):

        connection = get_connection()
        cursor = connection.cursor()

        query = "DELETE FROM patients WHERE id=%s"

        cursor.execute(query, (patient_id,))

        connection.commit()

        cursor.close()
        connection.close()

        return "Patient Deleted Successfully"