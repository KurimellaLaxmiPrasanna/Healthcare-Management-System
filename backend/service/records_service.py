from database.db_connection import get_connection


class RecordsService:

    @staticmethod
    def get_all_patients():

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM patients"

        cursor.execute(query)

        patients = cursor.fetchall()

        cursor.close()
        connection.close()

        return patients