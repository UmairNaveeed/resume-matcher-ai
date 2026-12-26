import random
from datetime import date, timedelta
import json
import os


SEED = 42
START_DATE = date(2026, 7, 1)
rng = random.Random(SEED)



CITIES = ["Islamabad", "Karachi", "Lahore", "Faisalabad", "Gujranwala"]
YEARS = [0, 0, 0, 1, 2, 3, 5]
SKILLS = ["Python", "python ", "SQL", "Node.js", "NodeJS", "React", "Docker", "Git"]
TITLES = ["ML Engineer", "Backend Developer", "Data Analyst", "Frontend Developer"]


def make_candidate(number):
    how_many_skills = rng.randint(1, 5)
    city = rng.choice(CITIES)
    exp = rng.choice(YEARS)
    skills = rng.sample(SKILLS, how_many_skills)
    skills_text = ", ".join(skills)

    return {
        "candidate_id": f"C{number:03d}",
        "city": city,
        "years_exp": exp,
        "raw_skills": skills,
        "resume_text": f"Candidate has {exp} years of experience and skills in {skills_text}.",
    }


def make_job(number):
    title = rng.choice(TITLES)
    k = rng.randint(4, 7)
    picked = rng.sample(SKILLS, k)
    days = rng.randint(0, 150)

    return {
        "job_id": f"J{number:03d}",
        "title": title,
        "required_skills": picked[:3],
        "preferred_skills": picked[3:],
        "created_at": (START_DATE + timedelta(days=days)).isoformat(),
    }


def make_application(candidate, job):
    posted = date.fromisoformat(job["created_at"])
    applied = posted + timedelta(days=rng.randint(0, 30))

    return {
        "candidate_id": candidate["candidate_id"],
        "job_id": job["job_id"],
        "applied_at": applied.isoformat(),
        "shortlisted": rng.choice([0, 0, 0, 1]),
    }


candidates = [make_candidate(i) for i in range(1, 301)]
jobs = [make_job(i) for i in range(1, 61)]
applications = [
    make_application(rng.choice(candidates), rng.choice(jobs))
    for _ in range(1200)
]

print(len(candidates), len(jobs), len(applications))
print(jobs[0])
print(applications[0])

def save_jsonl(data,filename):
    with open(filename, "w") as file:
        for item in data:
            file.write(json.dumps(item) + "\n")

os.makedirs("data/synthetic",exist_ok=True)

save_jsonl(candidates,"data/synthetic/candidates.jsonl")
save_jsonl(jobs,"data/synthetic/jobs.jsonl")
save_jsonl(applications,"data/synthetic/applications.jsonl")