from flask import Flask, render_template, request
from model import recommend

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        interest = request.form["interest"]
        result = ", ".join(recommend(interest))
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)