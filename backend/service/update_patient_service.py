from database.db_connection import get_connection


class UpdatePatientService:

    @staticmethod
    def update_patient(patient):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        UPDATE patients
        SET patient_name=%s,
            age=%s,
            gender=%s,
            blood_group=%s,
            mobile=%s,
            address=%s,
            disease=%s
        WHERE id=%s
        """

        values = (
            patient["patient_name"],
            patient["age"],
            patient["gender"],
            patient["blood_group"],
            patient["mobile"],
            patient["address"],
            patient["disease"],
            patient["id"]
        )

        cursor.execute(query, values)

        connection.commit()

        cursor.close()
        connection.close()

        return "Patient Updated Successfully"