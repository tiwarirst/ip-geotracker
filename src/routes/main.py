"""
Main routes for the application.
"""

from flask import Blueprint, render_template, request, jsonify
from ..services.geolocation import get_ip_details

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return render_template('index.html')

@main.route('/track', methods=['POST'])
def track():
    ip = request.form.get('ip')
    if not ip:
        return jsonify({"status": "fail", "message": "No IP provided"})
    data = get_ip_details(ip)
    return jsonify(data)
