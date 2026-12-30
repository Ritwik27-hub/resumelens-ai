# ResumeLens AI

A local resume and job-description comparison tool. It reports text similarity, recognized skills, gaps to review, and suggestions. The application uses transparent text-processing rules and TF-IDF cosine similarity. It does not use a generative AI model or make hiring decisions.

## Quick start

Install Python 3.10 or newer. From the repository folder, run:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

On macOS or Linux, use `.venv/bin/python` in place of `.\.venv\Scripts\python.exe`.
Open http://127.0.0.1:5000 in your browser. Paste a resume or upload a TXT, text-based PDF, or DOCX file. Paste the job description and select **Analyze match**. Try the fictional files in `examples/`.

## How it works

1. Extract text from the uploaded file or use the pasted resume.
2. Tokenize both texts, remove common words, and calculate TF-IDF cosine similarity.
3. Recognize skills from a fixed vocabulary and compare the two sets.
4. Display the results and suggestions for skills to review.

The coverage score is the proportion of recognized job skills also found in the resume. It is unavailable when no known job skills are found. Similarity is a lexical measure, and neither score is a probability of getting hired. The vocabulary is in `resumelens/matcher.py`.

## Tests

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

## Project structure

- `app.py` — local Flask application
- `resumelens/matcher.py` — similarity, skill detection, and suggestions
- `resumelens/documents.py` — TXT, PDF and DOCX text extraction
- `templates/` and `static/` — web interface
- `tests/` — automated checks
- `examples/` — fictional sample inputs

## Privacy and limitations

The app processes input locally and does not intentionally save uploads or send them to external AI services. Use it on your own computer. Scanned PDFs need OCR, which is not included. Skill matching can miss synonyms, context, and negation. Review all suggestions and only include experience you actually have. Avoid using the scores to screen applicants.
