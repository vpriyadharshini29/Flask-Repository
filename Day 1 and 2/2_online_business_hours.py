from flask import Flask
from datetime import datetime
app = Flask(__name__)

@app.route("/")
def home():
    now = datetime.now().hour
    if 9 <= now < 18:
        return "<b>We are open!</b>"
    else:
        return "<b>Closed</b>"

@app.route("/contact")
def contact():
    return "<p>Email: support@myshop.com</p><hr><p>Phone: +91-9000000000</p>"

if __name__ == "__main__":
    app.run(debug=True)
