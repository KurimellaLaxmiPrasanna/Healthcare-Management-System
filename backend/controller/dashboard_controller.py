from flask import Blueprint, jsonify
from service.dashboard_service import DashboardService

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/dashboard", methods=["GET"])
def dashboard():

    data = DashboardService.get_dashboard_data()

    return jsonify(data)