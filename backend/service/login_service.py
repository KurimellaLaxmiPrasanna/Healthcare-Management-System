from database.db_connection import get_connection


class LoginService:

    @staticmethod
    def login_user(username, password):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        SELECT * FROM users
        WHERE username = %s AND password = %s
        """

        cursor.execute(query, (username, password))

        user = cursor.fetchone()

        cursor.close()
        connection.close()

        if user:
            return "Login Successful"
        else:
            return "Invalid Username or Password"