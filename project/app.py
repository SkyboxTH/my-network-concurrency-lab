import os
from flask import Flask, render_template, request
import threading

app = Flask(__name__)
log_lock = threading.Lock()
LOG_PATH = os.path.join(os.path.dirname(__file__), "log.txt")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/button_click", methods=["POST"])
def button_click():
    button = request.form.get("button")
    with log_lock:
        with open(LOG_PATH, "a") as log_file:
            log_file.write(f"Button {button} clicked\n")
    return "Logged", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)