
from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

# Password Strength Checking Function
def check_password(password):

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    # Check uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter")

    # Check lowercase letter
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter")

    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add a number")

    # Check special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Add a special character")

    # Determine password strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "strength": strength,
        "score": score,
        "suggestions": suggestions
    }


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Password Checking API
@app.route("/check", methods=["POST"])
def check():

    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid request"}), 400

    password = data.get("password", "")

    if not isinstance(password, str) or len(password) > 256:
        return jsonify({"error": "Invalid password"}), 400

    result = check_password(password)

    return jsonify(result)


# Run Application
if __name__ == "__main__":
    app.run(debug=True)
