from flask import Flask, render_template, request, redirect, session
from flask_session import Session
import sqlite3
import os

app = Flask(__name__)

# Flask settings
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Database route
DB_PATH = os.path.join("instance", "calories.db")

# Main Page
@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)