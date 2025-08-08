from flask import Flask
app = Flask(__name__)

@app.route("/")
def bmi_info():
    return "<p>Usage: /bmi/&lt;weight_kg&gt;/&lt;height_m&gt;</p>"

@app.route("/bmi/<float:weight>/<float:height>")
def bmi_calc(weight, height):
    bmi = round(weight / (height**2), 2)
    category = "Underweight" if bmi < 18.5 else "Normal" if bmi < 25 else "Overweight"
    return f"<p>Your BMI: {bmi} ({category})</p>"

if __name__ == "__main__":
    app.run(debug=True)
