# Run the notebook first, then run: python app.py
import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
model = joblib.load("house_price_model.pkl")


# Show the web page
@app.route("/")
def home():
    return render_template("index.html")


# JavaScript sends the house details here and gets the price back
@app.route("/predict", methods=["POST"])
def predict():
    house = request.get_json()

    # Change the values into numbers, the same way as in the notebook
    row = {
        "area": int(house["area"]),
        "bedrooms": int(house["bedrooms"]),
        "bathrooms": int(house["bathrooms"]),
        "stories": int(house["stories"]),
    }
    for name in ["mainroad", "guestroom", "basement", "hotwaterheating",
                 "airconditioning"]:
        row[name] = 1 if house[name] == "yes" else 0
    row["parking"] = int(house["parking"])
    row["prefarea"] = 1 if house["prefarea"] == "yes" else 0
    row["semi_furnished"] = 1 if house["furnishingstatus"] == "semi-furnished" else 0
    row["unfurnished"] = 1 if house["furnishingstatus"] == "unfurnished" else 0

    price = model.predict(pd.DataFrame([row]))[0]
    return jsonify({"price": round(float(price))})


if __name__ == "__main__":
    app.run()
