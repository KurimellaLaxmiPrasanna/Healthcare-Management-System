from flask import Blueprint, send_file
from service.pdf_service import PDFService

pdf_bp = Blueprint("pdf", __name__)


@pdf_bp.route("/download_pdf", methods=["GET"])
def download_pdf():

    file_name = PDFService.generate_patient_pdf()

    return send_file(
        file_name,
        as_attachment=True
    )