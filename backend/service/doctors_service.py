from database.db_connection import get_connection


class DoctorsService:

    @staticmethod
    def get_all_doctors():

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = "SELECT * FROM doctors"

        cursor.execute(query)

        doctors = cursor.fetchall()

        cursor.close()
        connection.close()

        return doctors