from database.db_connection import get_connection

class RegistrationService:

    @staticmethod
    def register_user(registration):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO users
        (first_name, last_name, username, email, mobile, password)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (
            registration.first_name,
            registration.last_name,
            registration.username,
            registration.email,
            registration.mobile,
            registration.password
        )

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        return "Registration Successful"