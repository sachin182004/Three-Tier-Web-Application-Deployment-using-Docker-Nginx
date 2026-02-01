from flask import Flask
import mysql.connector

app = Flask(__name__)

@app.route("/")
def home():
    db = mysql.connector.connect(
        host="db",
        user="root",
        password="root",
        database="company"
    )
    return "Three Tier Docker App Working!"

app.run(host="0.0.0.0", port=5000)
