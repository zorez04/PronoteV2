from flask import Blueprint, render_template, jsonify
from utils.database import sql
from flask import request

home_bp = Blueprint("home", __name__)

@home_bp.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        identifiant = request.form["identifiant"]
        mdp = request.form["password"]
        result = sql(f"""
        SELECT * FROM utilisateur WHERE identifiant='{identifiant}'
        """)
        if len(result)>0:
            if result[0]["password"] == mdp:
                return render_template("main.html")
            else:
                return render_template("home.html")


    return render_template("home.html")