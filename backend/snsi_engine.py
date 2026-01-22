"""
snsi_engine.py
Handles Soil Nutrient Suitability Index (SNSI) calculation
Scale: 1 - 100
"""

# -------------------------------
# IDEAL VALUES (Crop-wise)
# -------------------------------
CROP_IDEAL_VALUES = {
    "WHEAT": {
        "pH": (6.0, 7.5),
        "N": (120, 180),
        "P": (20, 40),
        "K": (120, 180),
        "OC": (0.6, 1.0)
    },
    "RICE": {
        "pH": (5.5, 7.0),
        "N": (100, 150),
        "P": (15, 35),
        "K": (100, 160),
        "OC": (0.5, 0.9)
    }
}

# -------------------------------
# WEIGHTS (Sum = 1.0)
# -------------------------------
PARAMETER_WEIGHTS = {
    "pH": 0.25,
    "N": 0.20,
    "P": 0.20,
    "K": 0.20,
    "OC": 0.15
}


# -------------------------------
# SCORING FUNCTION
# -------------------------------
def score_parameter(value, ideal_min, ideal_max):
    """
    Returns a score between 0 and 1
    """
    if value < ideal_min:
        return max(0, value / ideal_min)
    elif value > ideal_max:
        return max(0, ideal_max / value)
    else:
        return 1.0


# -------------------------------
# MAIN SNSI CALCULATION
# -------------------------------
def calculate_snsi(soil_data):
    """
    soil_data example:
    {
        "crop": "WHEAT",
        "pH": 6.8,
        "N": 150,
        "P": 30,
        "K": 140,
        "OC": 0.8
    }
    """

    crop = soil_data["crop"].upper()

    if crop not in CROP_IDEAL_VALUES:
        raise ValueError("Crop not supported for SNSI calculation")

    ideal = CROP_IDEAL_VALUES[crop]

    total_score = 0.0

    for param, weight in PARAMETER_WEIGHTS.items():
        value = soil_data.get(param)
        ideal_min, ideal_max = ideal[param]

        param_score = score_parameter(value, ideal_min, ideal_max)
        total_score += param_score * weight

    # Normalize to 1–100
    snsi = round(total_score * 100, 2)

    return snsi


# -------------------------------
# INTERPRETATION (Optional)
# -------------------------------
def snsi_category(snsi):
    if snsi <= 20:
        return "Very Poor"
    elif snsi <= 40:
        return "Poor"
    elif snsi <= 60:
        return "Moderate"
    elif snsi <= 80:
        return "Good"
    else:
        return "Excellent"
