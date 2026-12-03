from idlelib.debugger_r import close_subprocess_debugger

from flask import Flask, render_template, request
import numpy as np
import pickle

app = Flask(__name__)

# Load trained regression model
with open("house_price_prediction.pkl", "rb") as f:
    model = pickle.load(f)
# Exact city encoding in order of appearance from the dataset (no CSV needed)
city_mapping = {
    "Shoreline": 0, "Seattle": 1, "Kent": 2, "Bellevue": 3, "Redmond": 4,
    "Maple Valley": 5, "North Bend": 6, "Lake Forest Park": 7, "Sammamish": 8,
    "Auburn": 9, "Des Moines": 10, "Bothell": 11, "Federal Way": 12,
    "Kirkland": 13, "Issaquah": 14, "Woodinville": 15, "Normandy Park": 16,
    "Fall City": 17, "Renton": 18, "Carnation": 19, "Snoqualmie": 20,
    "Duvall": 21, "Burien": 22, "Covington": 23, "Inglewood-Finn Hill": 24,
    "Kenmore": 25, "Newcastle": 26, "Mercer Island": 27, "Black Diamond": 28,
    "Ravensdale": 29, "Clyde Hill": 30, "Algona": 31, "Skykomish": 32,
    "Tukwila": 33, "Vashon": 34, "Yarrow Point": 35, "SeaTac": 36,
    "Medina": 37, "Enumclaw": 38, "Snoqualmie Pass": 39, "Pacific": 40,
    "Beaux Arts Village": 41, "Preston": 42, "Milton": 43
}

# Alphabetical list for the HTML dropdown
city_dropdown_list = sorted(city_mapping.keys())

country_mapping = {
    "USA": 1
}


@app.route("/")
def home():
    return render_template("index.html", cities=city_dropdown_list)


@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Get numerical inputs
        bedrooms = float(request.form["bedrooms"])
        bathrooms = float(request.form["bathrooms"])
        sqft_living = float(request.form["sqft_living"])
        sqft_lot = float(request.form["sqft_lot"])
        floors = float(request.form["floors"])
        waterfront = float(request.form["waterfront"])
        view = float(request.form["view"])
        condition = float(request.form["condition"])
        sqft_above = float(request.form["sqft_above"])
        sqft_basement = float(request.form["sqft_basement"])
        yr_built = float(request.form["yr_built"])
        yr_renovated = float(request.form["yr_renovated"])

        # Encode city and country
        city = request.form["city"]
        city_encoded = city_mapping[city]
        country_encoded = country_mapping["USA"]

        # Arrange features in exact model order
        features = [
            bedrooms, bathrooms, sqft_living, sqft_lot, floors,
            waterfront, view, condition, sqft_above, sqft_basement,
            yr_built, yr_renovated, city_encoded, country_encoded
        ]

        # Convert into 2D NumPy array and predict
        final_features = np.array([features], dtype=float)
        prediction = model.predict(final_features)[0]

        output = "$ {:,.2f}".format(prediction)

        return render_template(
            "index.html",
            prediction_text=output,
            cities=city_dropdown_list
        )

    except Exception as e:
        print("Prediction Error:", e)
        return render_template(
            "index.html",
            prediction_text=f"Error in prediction: {e}",
            cities=city_dropdown_list
        )


if __name__ == "__main__":
    app.run(debug=True)