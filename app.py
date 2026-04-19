from flask import Flask, render_template, request
from model import recommend

app = Flask(__name__)

history = []

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        interest = request.form["interest"]
        result = recommend(interest)
        history.append((interest, result))

    return render_template("index.html", result=result, history=history)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)