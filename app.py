from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load saved objects
model = pickle.load(open("iris_data.sav", "rb"))
scaler = pickle.load(open("scaler.sav", "rb"))
encoder = pickle.load(open("encoder.sav", "rb"))


@app.route("/")
def homePage():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:

        sepal_length = float(request.form["sepal_length"])
        sepal_width = float(request.form["sepal_width"])
        petal_length = float(request.form["petal_length"])
        petal_width = float(request.form["petal_width"])

        data = np.array([[sepal_length,
                          sepal_width,
                          petal_length,
                          petal_width]])

        # Scale input
        scaled_data = scaler.transform(data)

        # Predict
        encoded_prediction = model.predict(scaled_data)

        # Decode
        prediction = encoder.inverse_transform(encoded_prediction)[0][0]

        return render_template(
            "index.html",
            prediction=prediction
        )

    except Exception as e:

        return render_template(
            "index.html",
            prediction=str(e)
        )


if __name__ == "__main__":
    app.run(debug=True)