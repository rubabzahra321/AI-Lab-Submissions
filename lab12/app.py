
from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

saved_data = joblib.load("model/model.joblib")

model = saved_data["model"]
accuracy = saved_data["accuracy"]

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    error = ""
    sweetness = ""
    sourness = ""
    weight = ""

   
    if request.method == "POST":

        try:
           
            sweetness = float(request.form.get("sweetness", ""))
            sourness = float(request.form.get("sourness", ""))
            weight = float(request.form.get("weight_g", ""))

          
            if (0 <= sweetness <= 10 and
                0 <= sourness <= 10 and
                50 <= weight <= 300):

               
                fruit_data = pd.DataFrame({
                    "sweetness": [sweetness],
                    "sourness": [sourness],
                    "weight_g": [weight]
                })

           
                result = model.predict(fruit_data)[0]

            else:
                error = "Enter valid values: ratings 0-10 and weight 50-300 g."

        except ValueError:
            error = "Please enter valid numeric values."


    return render_template(
        "index.html",
        result=result,
        error=error,
        accuracy=accuracy,
        sweetness=sweetness,
        sourness=sourness,
        weight=weight
    )

if __name__ == "__main__":
    app.run(debug=True)
