from flask import Flask, request, jsonify, session
from flask_cors import CORS
import os

# Local modules
from snsi_engine import calculate_snsi
from data_validation import validate_soil_data
from gis_processing import (
    generate_geojson_for_user,
    generate_geojson_for_admin
)
from database import (
    init_db,
    save_soil_data,
    get_user_by_username,
    get_all_latest_snsi
)

# -------------------------------
# APP SETUP
# -------------------------------
app = Flask(__name__)
app.secret_key = "snsi_secret_key"
CORS(app, supports_credentials=True)

UPLOAD_FOLDER = "../data/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# -------------------------------
# INIT DB
# -------------------------------
@app.before_first_request
def initialize():
    init_db()

# -------------------------------
# AUTH ROUTES
# -------------------------------
@app.route("/login", methods=["POST"])
def login():
    data = request.json

    user = get_user_by_username(data.get("username"))
    if not user or user["password"] != data.get("password"):
        return jsonify({"error": "Invalid credentials"}), 401

    session["user_id"] = user["id"]
    session["role"] = user["role"]
    session["district_id"] = user["district_id"]

    return jsonify({
        "message": "Login successful",
        "role": user["role"]
    })


@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Logged out successfully"})

# -------------------------------
# SOIL DATA UPLOAD (USER ONLY)
# -------------------------------
@app.route("/upload-soil-data", methods=["POST"])
def upload_soil_data():
    if session.get("role") != "USER":
        return jsonify({"error": "Unauthorized"}), 403

    data = request.json
    data["district_id"] = session["district_id"]

    # Validate soil parameters
    is_valid, msg = validate_soil_data(data)
    if not is_valid:
        return jsonify({"error": msg}), 400

    # Calculate SNSI
    snsi_value = calculate_snsi(data)

    # Save to DB
    save_soil_data(data, snsi_value)

    return jsonify({
        "message": "Soil data uploaded successfully",
        "SNSI": snsi_value
    })

# -------------------------------
# USER MAP (SINGLE DISTRICT)
# -------------------------------
@app.route("/map/user", methods=["GET"])
def user_map():
    if session.get("role") != "USER":
        return jsonify({"error": "Unauthorized"}), 403

    district_id = session.get("district_id")
    geojson = generate_geojson_for_user(district_id)

    return jsonify(geojson)

# -------------------------------
# ADMIN MAP (ALL DISTRICTS)
# -------------------------------
@app.route("/map/admin", methods=["GET"])
def admin_map():
    if session.get("role") != "ADMIN":
        return jsonify({"error": "Unauthorized"}), 403

    geojson = generate_geojson_for_admin()
    return jsonify(geojson)

# -------------------------------
# GRAPH / STATISTICS DATA
# -------------------------------
@app.route("/snsi/graph-data", methods=["GET"])
def graph_data():
    if session.get("role") not in ["USER", "ADMIN"]:
        return jsonify({"error": "Unauthorized"}), 403

    if session["role"] == "USER":
        district_id = session["district_id"]
        data = get_all_latest_snsi(district_id=district_id)
    else:
        data = get_all_latest_snsi()

    return jsonify(data)

# -------------------------------
# HEALTH CHECK
# -------------------------------
@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "SNSI backend running"})

# -------------------------------
# MAIN
# -------------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
