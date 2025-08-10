from flask import Flask, render_template, request
from app.predict_heart_disease import predict

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        try:
            # Get form data & convert to proper types
            patient_input = {
                'restingBP': int(request.form['restingBP']),
                'serumcholestrol': int(request.form['serumcholestrol']),
                'maxheartrate': int(request.form['maxheartrate']),
                'oldpeak': float(request.form['oldpeak']),
                'age': int(request.form['age']),
                'slope_1': int(request.form['slope_1']),
                'chestpain_0': int(request.form['chestpain_0']),
                'chestpain_2': int(request.form['chestpain_2']),
                'gender': int(request.form['gender']),
                'restingrelectro_0': int(request.form['restingrelectro_0']),
                'noofmajorvessels_2': int(request.form['noofmajorvessels_2'])
            }

            # Prediction only
            prediction = predict(patient_input)

            return render_template("result.html", prediction=prediction)

        except Exception as e:
            return f"Error: {str(e)}"
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
