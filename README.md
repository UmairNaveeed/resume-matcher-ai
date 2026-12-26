# resume-matcher-ai

Seeded synthetic data for a resume-to-job matching project.

## Setup

Run all commands from the project root.

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Generate the data:

   ```bash
   python src/matcher/data_gen.py
   ```

## Test

```bash
pytest tests
```

- Synthetic data for candidates, job postings and applications.
- 300 candidates, 60 job postings and 1,200 applications.
- A fixed seed (42) makes it reproducible: anyone running this code with the same Python version should get the exact same data.