from database.db_connection import get_connection

class PatientService:

    @staticmethod
    def register_patient(patient):

        connection = get_connection()
        cursor = connection.cursor()

        query = """
        INSERT INTO patients
        (patient_name, age, gender, blood_group, mobile, address, disease)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            patient.patient_name,
            patient.age,
            patient.gender,
            patient.blood_group,
            patient.mobile,
            patient.address,
            patient.disease
        )

        cursor.execute(query, values)
        connection.commit()

        cursor.close()
        connection.close()

        return "Patient Registered Successfully"