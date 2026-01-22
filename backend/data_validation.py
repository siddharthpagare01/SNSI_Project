"""
data_validation.py
Validates soil input data before SNSI calculation
"""

# -------------------------------
# REQUIRED FIELDS
# -------------------------------
REQUIRED_FIELDS = [
    "district_id",
    "crop",
    "pH",
    "N",
    "P",
    "K",
    "OC"
]

# -------------------------------
# ACCEPTABLE RANGES (Generic)
# -------------------------------
VALID_RANGES = {
    "pH": (3.5, 9.5),
    "N": (0, 500),     # kg/ha
    "P": (0, 300),     # kg/ha
    "K": (0, 500),     # kg/ha
    "OC": (0.0, 5.0)   # %
}


# -------------------------------
# MAIN VALIDATION FUNCTION
# -------------------------------
def validate_soil_data(data):
    """
    Returns (True, "OK") or (False, "Error message")
    """

    # 1️⃣ Check required fields
    for field in REQUIRED_FIELDS:
        if field not in data:
            return False, f"Missing required field: {field}"

    # 2️⃣ Validate crop
    if not isinstance(data["crop"], str) or not data["crop"].strip():
        return False, "Invalid crop value"

    # 3️⃣ Validate numeric parameters
    for param, (min_val, max_val) in VALID_RANGES.items():
        try:
            value = float(data[param])
        except (ValueError, TypeError):
            return False, f"{param} must be a numeric value"

        if not (min_val <= value <= max_val):
            return False, f"{param} out of valid range ({min_val} - {max_val})"

    # 4️⃣ Validate district ID
    if not isinstance(data["district_id"], str):
        return False, "Invalid district_id"

    return True, "OK"


# -------------------------------
# CSV ROW VALIDATION (Optional)
# -------------------------------
def validate_csv_row(row):
    """
    Validate a single CSV row dictionary
    """
    return validate_soil_data(row)
