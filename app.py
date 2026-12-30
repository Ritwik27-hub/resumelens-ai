"""Run the local ResumeLens web app with: python app.py"""
from flask import Flask, render_template, request
from resumelens.documents import read_document
from resumelens.matcher import analyze

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024


@app.route("/", methods=["GET", "POST"])
def index():
    result, error = None, None
    resume = request.form.get("resume", "")
    job = request.form.get("job", "")
    if request.method == "POST":
        upload = request.files.get("file")
        try:
            if upload and upload.filename:
                resume = read_document(upload.filename, upload.read())
            result = analyze(resume, job)
        except (ValueError, UnicodeError, OSError) as exc:
            error = str(exc)
        except Exception:
            error = "Could not read that document. Try a text-based PDF, DOCX, or TXT file."
    return render_template("index.html", result=result, error=error, resume=resume, job=job)


@app.errorhandler(413)
def too_large(_error):
    return render_template("index.html", result=None, error="Upload must be under 5 MB.",
                           resume="", job=""), 413


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
