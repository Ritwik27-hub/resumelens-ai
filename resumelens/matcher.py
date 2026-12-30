"""Local, explainable resume matching. Scores are text similarity, not hiring decisions."""
import math
import re
from collections import Counter

SKILLS = (
    "python", "sql", "excel", "power bi", "tableau", "pandas", "numpy",
    "scikit-learn", "pytorch", "tensorflow", "machine learning", "deep learning",
    "statistics", "data visualization", "data analysis", "javascript",
    "typescript", "react", "html", "css", "java", "c++", "c#", "git",
    "docker", "kubernetes", "aws", "azure", "gcp", "fastapi", "flask",
    "rest api", "postgresql", "mysql", "linux", "agile", "communication",
    "project management", "pytorch", "natural language processing",
)
ALIASES = {"scikit-learn": ("sklearn", "scikit learn"), "power bi": ("powerbi",),
           "data visualization": ("data visualisation",), "rest api": ("rest apis", "restful api"),
           "natural language processing": ("nlp",), "machine learning": ("ml",)}
STOP = set("a an and are as at be by for from in is it of on or our the to we with you your "
           "will have has that this their ability required preferred experience skills job role".split())


def extract_skills(text):
    """Return recognized skills with word boundaries, including common aliases."""
    found = set()
    for skill in set(SKILLS):
        for term in (skill, *ALIASES.get(skill, ())):
            if re.search(r"(?<![\w])" + re.escape(term) + r"(?![\w])", text, re.I):
                found.add(skill)
                break
    return found


def tokens(text):
    """Tokenize words for the local similarity calculation."""
    return [word for word in re.findall(r"[a-z0-9]+", text.lower())
            if word not in STOP and len(word) > 1]


def cosine_tfidf(first, second):
    """Cosine similarity using smoothed two-document TF-IDF weights."""
    counts = [Counter(tokens(first)), Counter(tokens(second))]
    vocabulary = counts[0].keys() | counts[1].keys()
    weights = {word: math.log(3 / (1 + sum(word in c for c in counts))) + 1
               for word in vocabulary}
    vectors = [{word: n * weights[word] for word, n in c.items()} for c in counts]
    norm = math.sqrt(sum(v * v for v in vectors[0].values()) *
                     sum(v * v for v in vectors[1].values()))
    if not norm:
        return 0.0
    return min(1.0, sum(v * vectors[1].get(w, 0) for w, v in vectors[0].items()) / norm)


def analyze(resume, job):
    """Compare text and report recognized skills and actionable suggestions."""
    if not resume.strip() or not job.strip():
        raise ValueError("Enter both a resume and a job description.")
    resume_skills, job_skills = extract_skills(resume), extract_skills(job)
    matched = sorted(resume_skills & job_skills)
    missing = sorted(job_skills - resume_skills)
    coverage = len(matched) / len(job_skills) if job_skills else None
    suggestions = [f"If you have experience with {skill}, describe a specific example."
                   for skill in missing]
    if not job_skills:
        suggestions.append("No known skills were detected in the job description. Review it manually.")
    suggestions.append("Use truthful, specific achievements and measurable outcomes where possible.")
    return {"similarity": round(cosine_tfidf(resume, job) * 100, 1),
            "coverage": round(coverage * 100, 1) if coverage is not None else None,
            "matched": matched, "missing": missing, "suggestions": suggestions}
