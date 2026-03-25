from flask import Flask, render_template, request
from model import generate_subjects
from utils import build_prompt

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    subjects = []

    if request.method == "POST":
        context = request.form.get("context")
        tone = request.form.get("tone")

        prompt = build_prompt(context, tone)
        subjects = generate_subjects(prompt)

    return render_template("index.html", subjects=subjects)

if __name__ == "__main__":
    app.run(debug=True)