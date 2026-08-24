from database.db_connection import get_connection
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors


class PDFService:

    @staticmethod
    def generate_patient_pdf():

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT patient_name, age, gender, blood_group,
                   mobile, address, disease
            FROM patients
        """)

        patients = cursor.fetchall()

        cursor.close()
        connection.close()

        pdf = SimpleDocTemplate("patients_report.pdf", pagesize=letter)

        data = [
            [
                "Patient",
                "Age",
                "Gender",
                "Blood Group",
                "Mobile",
                "Address",
                "Disease"
            ]
        ]

        for patient in patients:
            data.append(list(patient))

        table = Table(data)

        table.setStyle(TableStyle([
            ("BACKGROUND", (0,0), (-1,0), colors.blue),
            ("TEXTCOLOR", (0,0), (-1,0), colors.white),
            ("GRID", (0,0), (-1,-1), 1, colors.black),
            ("BACKGROUND", (0,1), (-1,-1), colors.beige),
            ("ALIGN", (0,0), (-1,-1), "CENTER")
        ]))

        pdf.build([table])

        return "patients_report.pdf"