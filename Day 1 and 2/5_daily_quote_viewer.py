from flask import Flask
from datetime import datetime
app = Flask(__name__)

quotes = [
    "Believe in yourself!",
    "Stay positive, work hard.",
    "Never give up.",
    "Dream big.",
    "Focus on the good.",
    "Be kind always.",
    "You are stronger than you think."
]

@app.route("/")
def daily_quote():
    day = datetime.today().weekday()
    return f"<p style='color:blue;font-size:20px'>{quotes[day]}</p>"

@app.route("/quote/<day>")
def quote_by_day(day):
    days = ["monday","tuesday","wednesday","thursday","friday","saturday","sunday"]
    if day.lower() in days:
        return f"<p style='color:green'>{quotes[days.index(day.lower())]}</p>"
    return "Invalid day."

if __name__ == "__main__":
    app.run(debug=True)
