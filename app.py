from flask import Flask, render_template, request
from utils import generate_subjects

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    print("Route hit!")  
    subjects = []

    if request.method == "POST":
        context = request.form.get("context")
        tone = request.form.get("tone")

        print("Input:", context, tone)  

        subjects = generate_subjects(context, tone)

    return render_template("index.html", subjects=subjects)

if __name__ == "__main__":
    app.run(debug=True)