from flask import Flask, render_template, request
import os
from config import *
from utils.text_extractor import extract_text
from models.skill_matcher import match_skills
from utils.resume_scorer import score_resume
from utils.ai_suggestions import generate_suggestions

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    if "resume" not in request.files:
        return "No file uploaded"

    file = request.files["resume"]

    if file.filename == "":
        return "No file selected"

    if file and allowed_file(file.filename):

        filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(filepath)

        text = extract_text(filepath)

        skills = match_skills(text)
        score = score_resume(skills)

        # 🔥 Ollama AI Suggestions
        suggestions = generate_suggestions(text[:2000])

        return render_template(
            "result.html",
            skills=skills,
            score=score,
            suggestions=suggestions
        )


if __name__ == "__main__":
    app.run(debug=True)