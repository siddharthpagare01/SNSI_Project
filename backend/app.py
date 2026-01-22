from flask import Flask, request, jsonify, session
from flask_cors import CORS
import os

# Local modules
from snsi_engine import calculate_snsi
from data_validation import validate_soil_data
from gis_processing import generate_geojson_for_user, generate_geojson_for_admin
from database import (
    init_db,
    save_soil_data,
    get_user_by_username,
    get_all_latest_snsi
)

app = Flask(__name__)
app.secret_key = "snsi_secret_key"
CORS(app)

UPLOAD_FOLDER = "../data/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# -------------------------------
# INIT
# -------------------------------
@app.before_first_request
def initialize():
    init_db()


# -------------------------------
# AUTH
# -------------------------------
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    user = get_user_by_username(data["username"])

    if not user or user["password"] != data["password"]:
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
    return jsonify({"message": "Logged out"})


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
    valid, msg = validate_soil_data(data)
    if not valid:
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
# MAP FOR USER (SINGLE DISTRICT)
# -------------------------------
@app.route("/map/user", methods=["GET"])
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
# -------------------------------
# MAIN
def user_map():
    if session.get("role") != "USER":
        return jsonify({"error": "Unauthorized"}), 403
    return jsonify(data)



    else:
        data = get_all_latest_snsi()

    district_id = session["district_id"]
    geojson = generate_geojson_for_user(district_id)
        data = get_all_latest_snsi(district_id=district_id)

        district_id = session["district_id"]
    return jsonify(geojson)

def graph_data():
    if session.get("role") == "USER":
# -------------------------------
@app.route("/snsi/graph-data", methods=["GET"])
# -------------------------------
# GRAPH DATA

    geojson = generate_geojson_for_admin()
    return jsonify(geojson)
# -------------------------------
        return jsonify({"error": "Unauthorized"}), 403

# MAP FOR ADMIN (ALL DISTRICTS)
    if session.get("role") != "ADMIN":
def admin_map():
# -------------------------------
@app.route("/map/admin", methods=["GET"])

