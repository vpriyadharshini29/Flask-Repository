from flask import Flask
app = Flask(__name__)

@app.route("/hello/<name>")
def hello(name):
    return f"<p>Hello, {name}!</p>"

@app.route("/greet/<name>/<time>")
def greet(name, time):
    greeting = "Good Morning" if time.lower() == "morning" else "Good Evening"
    return f"<p>{greeting} {name}!</p>"

if __name__ == "__main__":
    app.run(debug=True)
