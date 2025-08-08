from flask import Flask
import platform, socket
app = Flask(__name__)

@app.route("/")
def server_info():
    return f"<p>Host: {socket.gethostname()}</p><p>IP: {socket.gethostbyname(socket.gethostname())}</p><p>Python Version: {platform.python_version()}</p>"

@app.route("/status")
def server_status():
    if app.debug:
        return "Running in Debug Mode"
    return "Running in Production Mode"

if __name__ == "__main__":
    app.run(debug=True, port=8000)
