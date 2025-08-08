from flask import Flask
import random
app = Flask(__name__)

messages = [
    "Keep pushing forward!",
    "You can do it!",
    "Success is near!",
    "Stay focused!",
    "Make today count!"
]

@app.route("/message")
def message_random():
    return f"<p style='color:purple'>{random.choice(messages)}</p>"

@app.route("/message/<int:index>")
def message_by_index(index):
    if 0 <= index < len(messages):
        return f"<p style='color:orange'>{messages[index]}</p>"
    return "Invalid index."

if __name__ == "__main__":
    app.run(debug=True)
